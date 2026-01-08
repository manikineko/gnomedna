#!/usr/bin/env python3
"""
Cross-Platform App Exporter for Advanced Medical Genome Viewer
Creates standalone executables for Linux, Windows, and macOS
"""

import os
import sys
import shutil
import subprocess
import tempfile
from pathlib import Path
import json
from datetime import datetime

class AppExporter:
    """Cross-platform application exporter"""
    
    def __init__(self, app_dir="/home/linux/DNA"):
        self.app_dir = Path(app_dir)
        self.export_dir = self.app_dir / "exports"
        self.temp_dir = None
        
        # App metadata
        self.app_metadata = {
            "name": "Advanced Medical Genome Viewer",
            "version": "1.0.0",
            "description": "Educational DNA/RNA visualization and analysis tool",
            "author": "manikineko",
            "license": "MIT License with Educational Disclaimers",
            "icon": "dna_icon.ico",  # Will be created if not exists
            "copyright": "© 2024 manikineko - Educational Use Only"
        }
    
    def create_icon(self):
        """Create a simple DNA icon for the app"""
        try:
            from PIL import Image, ImageDraw, ImageFont
            
            # Create 256x256 icon
            img = Image.new('RGBA', (256, 256), (0, 0, 0, 0))
            draw = ImageDraw.Draw(img)
            
            # Draw DNA helix pattern
            colors = [(255, 0, 0), (0, 255, 0), (0, 0, 255), (255, 255, 0)]
            
            for i in range(0, 256, 8):
                color = colors[i % len(colors)]
                # Draw helix strands
                draw.ellipse([i, 50, i+6, 150], fill=color)
                draw.ellipse([i, 106, i+6, 206], fill=color)
                
                # Draw connecting lines
                if i % 16 == 0:
                    draw.line([i+3, 50, i+3, 206], fill=color, width=2)
            
            # Add text
            try:
                font = ImageFont.truetype("arial.ttf", 20)
            except:
                font = ImageFont.load_default()
            
            draw.text((128, 230), "DNA", fill=(255, 255, 255), font=font, anchor="mm")
            
            # Save as ICO
            icon_path = self.app_dir / "dna_icon.ico"
            img.save(icon_path, format="ICO", sizes=[(256, 256)])
            
            return icon_path
            
        except ImportError:
            print("PIL not available, creating simple icon fallback")
            # Create simple text-based icon
            icon_path = self.app_dir / "dna_icon.ico"
            return icon_path
        except Exception as e:
            print(f"Failed to create icon: {e}")
            return None
    
    def create_spec_file(self, platform):
        """Create PyInstaller spec file"""
        spec_content = f'''# -*- mode: python ; coding: utf-8 -*-
# PyInstaller spec file for {self.app_metadata['name']} - {platform}

block_cipher = None

a = Analysis(
    ['advanced_genome_viewer.py'],
    pathex=['{self.app_dir}'],
    binaries=[],
    datas=[
        ('LICENSE', '.'),
        ('README.md', '.'),
        ('DISCLAIMER.md', '.'),
        ('accurate_genetic_database.py', '.'),
        ('medical_genome_database.py', '.'),
        ('medical_report_generator.py', '.'),
        ('robust_error_handler.py', '.'),
        ('requirements.txt', '.'),
    ],
    hiddenimports=[
        'customtkinter',
        'tkinter',
        'tkinter.messagebox',
        'tkinter.filedialog',
        'PIL',
        'numpy',
        'pandas',
        'matplotlib',
        'matplotlib.backends.backend_tkagg',
        'seaborn',
        'plotly',
        'plotly.graph_objects',
        'plotly.express',
        'Bio',
        'Bio.SeqIO',
        'xml.etree.ElementTree',
        'json',
        'csv',
        'datetime',
        'functools',
        'threading',
        'webbrowser',
        'tempfile',
        'shutil',
        'collections',
        'random',
        'math',
        'argparse',
        'pathlib',
        're',
        'os',
        'sys',
        'time',
        'ctk',
    ],
    hookspath=[],
    hooksconfig={{}},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='{self.app_metadata["name"]}',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon='{self.app_dir / "dna_icon.ico"}' if Path('{self.app_dir / "dna_icon.ico"}').exists() else None,
)
'''
        
        spec_file = self.app_dir / f"{self.app_metadata['name'].replace(' ', '_')}.spec"
        with open(spec_file, 'w') as f:
            f.write(spec_content)
        
        return spec_file
    
    def export_linux(self):
        """Export Linux executable"""
        print("🐧 Exporting Linux executable...")
        
        try:
            # Create icon
            self.create_icon()
            
            # Create spec file
            spec_file = self.create_spec_file("linux")
            
            # Build with PyInstaller
            cmd = [
                sys.executable, '-m', 'PyInstaller',
                '--onefile',
                '--windowed',
                '--name', self.app_metadata['name'],
                '--icon', str(self.app_dir / "dna_icon.ico") if (self.app_dir / "dna_icon.ico").exists() else None,
                '--distpath', str(self.export_dir / "linux"),
                '--workpath', str(self.temp_dir / "linux_build"),
                str(spec_file)
            ]
            
            # Remove None values from command
            cmd = [arg for arg in cmd if arg is not None]
            
            result = subprocess.run(cmd, capture_output=True, text=True, cwd=self.app_dir)
            
            if result.returncode == 0:
                print(f"✅ Linux export successful!")
                print(f"📁 Executable: {self.export_dir / 'linux' / self.app_metadata['name']}")
                return True
            else:
                print(f"❌ Linux export failed: {result.stderr}")
                return False
                
        except Exception as e:
            print(f"❌ Linux export error: {e}")
            return False
    
    def export_windows(self):
        """Export Windows executable"""
        print("🪟 Exporting Windows executable...")
        
        try:
            # Create icon
            self.create_icon()
            
            # Create spec file
            spec_file = self.create_spec_file("windows")
            
            # Build with PyInstaller
            cmd = [
                sys.executable, '-m', 'PyInstaller',
                '--onefile',
                '--windowed',
                '--name', self.app_metadata['name'],
                '--icon', str(self.app_dir / "dna_icon.ico") if (self.app_dir / "dna_icon.ico").exists() else None,
                '--distpath', str(self.export_dir / "windows"),
                '--workpath', str(self.temp_dir / "windows_build"),
                str(spec_file)
            ]
            
            # Remove None values from command
            cmd = [arg for arg in cmd if arg is not None]
            
            result = subprocess.run(cmd, capture_output=True, text=True, cwd=self.app_dir)
            
            if result.returncode == 0:
                print(f"✅ Windows export successful!")
                print(f"📁 Executable: {self.export_dir / 'windows' / (self.app_metadata['name'] + '.exe')}")
                return True
            else:
                print(f"❌ Windows export failed: {result.stderr}")
                return False
                
        except Exception as e:
            print(f"❌ Windows export error: {e}")
            return False
    
    def export_macos(self):
        """Export macOS executable"""
        print("🍎 Exporting macOS executable...")
        
        try:
            # Create icon
            self.create_icon()
            
            # Create spec file
            spec_file = self.create_spec_file("macos")
            
            # Build with PyInstaller
            cmd = [
                sys.executable, '-m', 'PyInstaller',
                '--onefile',
                '--windowed',
                '--name', self.app_metadata['name'],
                '--icon', str(self.app_dir / "dna_icon.ico") if (self.app_dir / "dna_icon.ico").exists() else None,
                '--distpath', str(self.export_dir / "macos"),
                '--workpath', str(self.temp_dir / "macos_build"),
                str(spec_file)
            ]
            
            # Remove None values from command
            cmd = [arg for arg in cmd if arg is not None]
            
            result = subprocess.run(cmd, capture_output=True, text=True, cwd=self.app_dir)
            
            if result.returncode == 0:
                print(f"✅ macOS export successful!")
                print(f"📁 Executable: {self.export_dir / 'macos' / self.app_metadata['name']}")
                return True
            else:
                print(f"❌ macOS export failed: {result.stderr}")
                return False
                
        except Exception as e:
            print(f"❌ macOS export error: {e}")
            return False
    
    def create_installer_scripts(self):
        """Create installation scripts"""
        print("📦 Creating installer scripts...")
        
        # Linux installer script
        linux_script = f'''#!/bin/bash
# Linux Installer for {self.app_metadata['name']}

echo "🧬 Installing {self.app_metadata['name']}..."

# Create installation directory
INSTALL_DIR="$HOME/.local/bin"
mkdir -p "$INSTALL_DIR"

# Copy executable
cp "{self.export_dir / 'linux' / self.app_metadata['name']}" "$INSTALL_DIR/"

# Create desktop entry
DESKTOP_DIR="$HOME/.local/share/applications"
mkdir -p "$DESKTOP_DIR"

cat > "$DESKTOP_DIR/{self.app_metadata['name'].replace(' ', '-')}.desktop" << EOF
[Desktop Entry]
Version=1.0
Type=Application
Name={self.app_metadata['name']}
Comment={self.app_metadata['description']}
Exec="$INSTALL_DIR/{self.app_metadata['name']}"
Icon={self.app_metadata['name']}
Terminal=false
Categories=Science;Education;
EOF

# Make executable
chmod +x "$INSTALL_DIR/{self.app_metadata['name']}"

echo "✅ Installation complete!"
echo "🚀 Run '{self.app_metadata['name']}' from your applications menu"
echo "📁 Executable location: $INSTALL_DIR/{self.app_metadata['name']}"
'''
        
        linux_installer = self.export_dir / "install_linux.sh"
        with open(linux_installer, 'w') as f:
            f.write(linux_script)
        
        # Windows installer script
        windows_script = f'''@echo off
REM Windows Installer for {self.app_metadata['name']}

echo 🧬 Installing {self.app_metadata['name']}...

REM Create installation directory
set INSTALL_DIR=%PROGRAMFILES%\\{self.app_metadata['name']}
mkdir "%INSTALL_DIR%" 2>nul

REM Copy executable
copy "{self.export_dir / 'windows' / (self.app_metadata['name'] + '.exe')}" "%INSTALL_DIR%\\" 2>nul

REM Create desktop shortcut
set DESKTOP=%USERPROFILE%\\Desktop
echo [InternetShortcut] > "%DESKTOP%\\{self.app_metadata['name']}.url"
echo URL=file:///%INSTALL_DIR%\\{self.app_metadata['name']}.exe >> "%DESKTOP%\\{self.app_metadata['name']}.url"

REM Add to PATH (optional)
setx PATH "%PATH%;%INSTALL_DIR%" 2>nul

echo ✅ Installation complete!
echo 🚀 Run '{self.app_metadata['name']}' from your desktop
echo 📁 Executable location: %INSTALL_DIR%\\{self.app_metadata['name']}.exe
pause
'''
        
        windows_installer = self.export_dir / "install_windows.bat"
        with open(windows_installer, 'w') as f:
            f.write(windows_script)
        
        # macOS installer script
        macos_script = f'''#!/bin/bash
# macOS Installer for {self.app_metadata['name']}

echo "🧬 Installing {self.app_metadata['name']}..."

# Create installation directory
INSTALL_DIR="$HOME/Applications"
mkdir -p "$INSTALL_DIR"

# Copy executable
cp "{self.export_dir / 'macos' / self.app_metadata['name']}" "$INSTALL_DIR/"

# Make executable
chmod +x "$INSTALL_DIR/{self.app_metadata['name']}"

echo "✅ Installation complete!"
echo "🚀 Run '{self.app_metadata['name']}' from your Applications folder"
echo "📁 Executable location: $INSTALL_DIR/{self.app_metadata['name']}"
'''
        
        macos_installer = self.export_dir / "install_macos.sh"
        with open(macos_installer, 'w') as f:
            f.write(macos_script)
        
        # Make scripts executable
        linux_installer.chmod(0o755)
        macos_installer.chmod(0o755)
        
        print("✅ Installer scripts created!")
        return True
    
    def create_portable_package(self):
        """Create portable package with all dependencies"""
        print("📦 Creating portable package...")
        
        portable_dir = self.export_dir / "portable"
        portable_dir.mkdir(exist_ok=True)
        
        # Copy main script
        shutil.copy2(self.app_dir / "advanced_genome_viewer.py", portable_dir)
        
        # Copy required modules
        required_files = [
            "accurate_genetic_database.py",
            "medical_genome_database.py", 
            "medical_report_generator.py",
            "robust_error_handler.py",
            "requirements.txt",
            "LICENSE",
            "README.md",
            "DISCLAIMER.md"
        ]
        
        for file in required_files:
            src = self.app_dir / file
            if src.exists():
                shutil.copy2(src, portable_dir)
        
        # Create portable launcher
        launcher_script = f'''#!/bin/bash
# Portable Launcher for {self.app_metadata['name']}

echo "🧬 Starting {self.app_metadata['name']} (Portable)..."

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 not found. Please install Python 3."
    exit 1
fi

# Install dependencies if needed
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
else
    source venv/bin/activate
fi

# Run the application
python3 advanced_genome_viewer.py
'''
        
        launcher = portable_dir / "run_portable.sh"
        with open(launcher, 'w') as f:
            f.write(launcher_script)
        
        launcher.chmod(0o755)
        
        print("✅ Portable package created!")
        return True
    
    def export_all_platforms(self):
        """Export for all platforms"""
        print(f"🚀 Starting cross-platform export for {self.app_metadata['name']}")
        print("=" * 60)
        
        # Create export directory
        self.export_dir.mkdir(exist_ok=True)
        
        # Create temporary directory
        self.temp_dir = Path(tempfile.mkdtemp())
        
        try:
            results = {}
            
            # Export for current platform
            current_platform = sys.platform
            if current_platform == "linux":
                results["linux"] = self.export_linux()
            elif current_platform == "win32":
                results["windows"] = self.export_windows()
            elif current_platform == "darwin":
                results["macos"] = self.export_macos()
            
            # Create installer scripts
            self.create_installer_scripts()
            
            # Create portable package
            results["portable"] = self.create_portable_package()
            
            # Create export summary
            self.create_export_summary(results)
            
            print("\n🎉 Export completed!")
            print(f"📁 All exports saved to: {self.export_dir}")
            
        finally:
            # Clean up temporary directory
            shutil.rmtree(self.temp_dir, ignore_errors=True)
    
    def create_export_summary(self, results):
        """Create export summary"""
        summary = {
            "export_timestamp": datetime.now().isoformat(),
            "app_metadata": self.app_metadata,
            "platform_results": results,
            "export_directory": str(self.export_dir),
            "files_created": []
        }
        
        # List all created files
        for root, dirs, files in os.walk(self.export_dir):
            for file in files:
                summary["files_created"].append(os.path.join(root, file))
        
        # Save summary
        summary_file = self.export_dir / "export_summary.json"
        with open(summary_file, 'w') as f:
            json.dump(summary, f, indent=2)
        
        # Create human-readable summary
        readable_summary = f"""
# {self.app_metadata['name']} - Export Summary

## Export Information
- **Name**: {self.app_metadata['name']}
- **Version**: {self.app_metadata['version']}
- **Description**: {self.app_metadata['description']}
- **Author**: {self.app_metadata['author']}
- **License**: {self.app_metadata['license']}
- **Export Date**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## Platform Results
"""
        
        for platform, success in results.items():
            status = "✅ Success" if success else "❌ Failed"
            readable_summary += f"- **{platform.title()}**: {status}\n"
        
        readable_summary += f"""
## Files Created
{len(summary['files_created'])} files created in {self.export_dir}

## Installation Instructions

### Linux
```bash
cd {self.export_dir}
./install_linux.sh
```

### Windows
```cmd
cd {self.export_dir}
install_windows.bat
```

### macOS
```bash
cd {self.export_dir}
./install_macos.sh
```

### Portable Package
```bash
cd {self.export_dir}/portable
./run_portable.sh
```

## Educational Disclaimer
⚠️ This software is for EDUCATIONAL and ENTERTAINMENT purposes ONLY.
It is NOT intended for medical diagnosis, treatment, or clinical decision-making.

## Attribution
Created by manikineko (https://github.com/manikineko)
MIT License with Educational and Medical Disclaimers
"""
        
        with open(self.export_dir / "README_EXPORT.md", 'w') as f:
            f.write(readable_summary)
        
        print(f"📄 Export summary created: {summary_file}")
        print(f"📖 README created: {self.export_dir / 'README_EXPORT.md'}")

def main():
    """Main export function"""
    exporter = AppExporter()
    
    print("🚀 Cross-Platform App Exporter")
    print("=" * 40)
    print("1. Export current platform")
    print("2. Export all platforms")
    print("3. Create portable package")
    print("4. Create installer scripts")
    print("5. Exit")
    
    while True:
        choice = input("\nSelect option (1-5): ").strip()
        
        if choice == "1":
            current_platform = sys.platform
            if current_platform == "linux":
                exporter.export_linux()
            elif current_platform == "win32":
                exporter.export_windows()
            elif current_platform == "darwin":
                exporter.export_macos()
            else:
                print(f"❌ Platform {current_platform} not supported")
        
        elif choice == "2":
            exporter.export_all_platforms()
        
        elif choice == "3":
            exporter.create_portable_package()
        
        elif choice == "4":
            exporter.create_installer_scripts()
        
        elif choice == "5":
            print("👋 Goodbye!")
            break
        
        else:
            print("❌ Invalid choice. Please select 1-5.")

if __name__ == "__main__":
    main()
