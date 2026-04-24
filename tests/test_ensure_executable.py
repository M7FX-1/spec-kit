import sys
from unittest.mock import MagicMock

# Mock dependencies before any other imports
def setup_mocks():
    mock_modules = [
        "json5", "typer", "typer.core", "rich", "rich.console", "rich.panel",
        "rich.text", "rich.live", "rich.align", "rich.table", "rich.tree",
        "readchar", "readchar.key", "yaml", "packaging", "packaging.version"
    ]
    for module_name in mock_modules:
        m = MagicMock()
        # Some of these are imported as 'from x.y import z', so we need to mock both levels
        if module_name in ["typer", "rich", "packaging", "readchar"]:
             m.__path__ = []
        sys.modules[module_name] = m
        if module_name == "packaging.version":
            m.Version = MagicMock
            m.InvalidVersion = Exception

setup_mocks()

import os
import stat
from pathlib import Path
from unittest.mock import patch

import pytest

# Mocking internal imports that might fail due to other missing dependencies
with patch("specify_cli.integrations.INTEGRATION_REGISTRY", {}):
    from specify_cli import ensure_executable_scripts

def test_ensure_executable_scripts_windows_skip():
    """Verify that the function returns early on Windows without doing anything."""
    project_path = MagicMock(spec=Path)

    with patch("os.name", "nt"):
        # This should return immediately
        ensure_executable_scripts(project_path)

    # project_path should not have been used to construct subdirectories
    assert project_path.__truediv__.call_count == 0

@patch("os.name", "posix")
def test_ensure_executable_scripts_posix_success(tmp_path):
    """Test successful update of permissions for .sh files with shebangs."""
    scripts_dir = tmp_path / ".specify" / "scripts"
    scripts_dir.mkdir(parents=True)

    extensions_dir = tmp_path / ".specify" / "extensions"
    extensions_dir.mkdir(parents=True)

    # Valid script with shebang
    script1 = scripts_dir / "test.sh"
    script1.write_bytes(b"#!/bin/bash\necho hello")
    script1.chmod(0o644)

    # Valid script in subdirectory
    sub_dir = scripts_dir / "subdir"
    sub_dir.mkdir()
    script2 = sub_dir / "sub.sh"
    script2.write_bytes(b"#!/bin/sh\nexit 0")
    script2.chmod(0o644)

    # Valid script in extensions
    script3 = extensions_dir / "ext.sh"
    script3.write_bytes(b"#!/usr/bin/env bash\n")
    script3.chmod(0o644)

    ensure_executable_scripts(tmp_path)

    # Verify they are now executable (bitwise logic adds execute bits)
    assert (script1.stat().st_mode & 0o100) == 0o100
    assert (script2.stat().st_mode & 0o100) == 0o100
    assert (script3.stat().st_mode & 0o100) == 0o100

@patch("os.name", "posix")
def test_ensure_executable_scripts_ignores_non_sh(tmp_path):
    """Verify that files without .sh extension are ignored."""
    scripts_dir = tmp_path / ".specify" / "scripts"
    scripts_dir.mkdir(parents=True)

    other_file = scripts_dir / "test.py"
    other_file.write_bytes(b"#!/usr/bin/env python3\nprint('hi')")
    other_file.chmod(0o644)

    ensure_executable_scripts(tmp_path)

    # Should NOT be executable
    assert (other_file.stat().st_mode & 0o111) == 0

@patch("os.name", "posix")
def test_ensure_executable_scripts_ignores_no_shebang(tmp_path):
    """Verify that files without shebangs are ignored."""
    scripts_dir = tmp_path / ".specify" / "scripts"
    scripts_dir.mkdir(parents=True)

    no_shebang = scripts_dir / "test.sh"
    no_shebang.write_bytes(b"echo hello")
    no_shebang.chmod(0o644)

    ensure_executable_scripts(tmp_path)

    # Should NOT be executable
    assert (no_shebang.stat().st_mode & 0o111) == 0

@patch("os.name", "posix")
def test_ensure_executable_scripts_ignores_symlinks(tmp_path):
    """Verify that symlinks are ignored."""
    scripts_dir = tmp_path / ".specify" / "scripts"
    scripts_dir.mkdir(parents=True)

    target = tmp_path / "target.sh"
    target.write_bytes(b"#!/bin/bash\n")
    target.chmod(0o644)

    link = scripts_dir / "link.sh"
    link.symlink_to(target)

    ensure_executable_scripts(tmp_path)

    # Target should NOT have changed through the symlink check if the code correctly skips symlinks
    assert (target.stat().st_mode & 0o111) == 0

@patch("os.name", "posix")
def test_ensure_executable_scripts_with_tracker(tmp_path):
    """Verify StepTracker integration."""
    scripts_dir = tmp_path / ".specify" / "scripts"
    scripts_dir.mkdir(parents=True)

    script = scripts_dir / "test.sh"
    script.write_bytes(b"#!/bin/bash\n")
    script.chmod(0o644)

    tracker = MagicMock()

    ensure_executable_scripts(tmp_path, tracker=tracker)

    tracker.add.assert_called_once_with("chmod", "Set script permissions recursively")
    tracker.complete.assert_called_once_with("chmod", "1 updated")

@patch("os.name", "posix")
def test_ensure_executable_scripts_with_failures(tmp_path):
    """Verify failure handling and reporting."""
    scripts_dir = tmp_path / ".specify" / "scripts"
    scripts_dir.mkdir(parents=True)

    script = scripts_dir / "test.sh"
    script.write_bytes(b"#!/bin/bash\n")
    script.chmod(0o644)

    tracker = MagicMock()

    # Mock os.chmod to fail
    with patch("os.chmod", side_effect=OSError("Permission denied")):
        ensure_executable_scripts(tmp_path, tracker=tracker)

    tracker.add.assert_called_once_with("chmod", "Set script permissions recursively")
    tracker.error.assert_called_once()
    args, _ = tracker.error.call_args
    assert args[0] == "chmod"
    assert "0 updated, 1 failed" in args[1]
