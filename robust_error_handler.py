#!/usr/bin/env python3
"""
Robust Error Handler for Advanced Medical Genome Viewer
Provides comprehensive error handling and fallback mechanisms
"""

import traceback
import logging
from datetime import datetime
import os

class RobustErrorHandler:
    """Comprehensive error handling with fallbacks"""
    
    def __init__(self, log_file="logs/error_handler.log"):
        self.log_file = log_file
        self.setup_logging()
    
    def setup_logging(self):
        """Setup logging configuration"""
        try:
            os.makedirs(os.path.dirname(self.log_file), exist_ok=True)
            logging.basicConfig(
                level=logging.INFO,
                format='%(asctime)s - %(levelname)s - %(message)s',
                handlers=[
                    logging.FileHandler(self.log_file),
                    logging.StreamHandler()
                ]
            )
        except Exception as e:
            print(f"Failed to setup logging: {e}")
    
    def safe_execute(self, func, *args, fallback=None, error_message="Operation failed", **kwargs):
        """Execute function with comprehensive error handling"""
        try:
            return func(*args, **kwargs)
        except Exception as e:
            error_info = {
                'timestamp': datetime.now().isoformat(),
                'function': func.__name__ if hasattr(func, '__name__') else str(func),
                'error': str(e),
                'traceback': traceback.format_exc(),
                'args': str(args)[:200],  # Limit args length
                'kwargs': str(kwargs)[:200]  # Limit kwargs length
            }
            
            logging.error(f"Error in {error_info['function']}: {error_info['error']}")
            logging.error(f"Traceback: {error_info['traceback']}")
            
            if fallback:
                try:
                    return fallback(*args, **kwargs)
                except Exception as fallback_error:
                    logging.error(f"Fallback also failed: {fallback_error}")
                    return None
            
            return None
    
    def safe_import(self, module_name, fallback_module=None):
        """Safely import module with fallback"""
        try:
            import importlib
            return importlib.import_module(module_name)
        except ImportError as e:
            logging.warning(f"Failed to import {module_name}: {e}")
            if fallback_module:
                try:
                    import importlib
                    return importlib.import_module(fallback_module)
                except ImportError as fallback_error:
                    logging.error(f"Fallback module {fallback_module} also failed: {fallback_error}")
            return None
    
    def safe_file_operation(self, operation, file_path, *args, **kwargs):
        """Safely perform file operations"""
        try:
            return operation(file_path, *args, **kwargs)
        except FileNotFoundError:
            logging.error(f"File not found: {file_path}")
            return None
        except PermissionError:
            logging.error(f"Permission denied: {file_path}")
            return None
        except UnicodeDecodeError:
            logging.error(f"Encoding error: {file_path}")
            return None
        except Exception as e:
            logging.error(f"File operation failed: {file_path} - {e}")
            return None
    
    def safe_gui_operation(self, operation, *args, **kwargs):
        """Safely perform GUI operations"""
        try:
            return operation(*args, **kwargs)
        except Exception as e:
            logging.error(f"GUI operation failed: {e}")
            return None
    
    def validate_sequence(self, sequence):
        """Validate and clean sequence"""
        if not sequence:
            return None
        
        try:
            # Remove whitespace and convert to uppercase
            clean_sequence = ''.join(sequence.split()).upper()
            
            # Check for valid nucleotides
            valid_bases = {'A', 'T', 'G', 'C', 'U', 'N'}
            if not all(base in valid_bases for base in clean_sequence):
                # Remove invalid characters
                clean_sequence = ''.join(base for base in clean_sequence if base in valid_bases)
            
            return clean_sequence if clean_sequence else None
            
        except Exception as e:
            logging.error(f"Sequence validation failed: {e}")
            return None
    
    def safe_sequence_analysis(self, sequence):
        """Safely analyze sequence"""
        try:
            if not sequence:
                return None
            
            # Validate sequence
            clean_sequence = self.validate_sequence(sequence)
            if not clean_sequence:
                return None
            
            # Basic analysis
            analysis = {
                'length': len(clean_sequence),
                'type': 'RNA' if 'U' in clean_sequence else 'DNA',
                'composition': {},
                'gc_content': 0
            }
            
            # Calculate composition
            bases = ['A', 'T', 'G', 'C', 'U']
            for base in bases:
                count = clean_sequence.count(base)
                analysis['composition'][base] = count
            
            # Calculate GC content
            total = sum(analysis['composition'].values())
            if total > 0:
                gc_count = analysis['composition'].get('G', 0) + analysis['composition'].get('C', 0)
                analysis['gc_content'] = (gc_count / total) * 100
            
            return analysis
            
        except Exception as e:
            logging.error(f"Sequence analysis failed: {e}")
            return None
    
    def safe_export(self, data, file_path, format_type='txt'):
        """Safely export data"""
        try:
            os.makedirs(os.path.dirname(file_path), exist_ok=True)
            
            if format_type.lower() == 'json':
                import json
                with open(file_path, 'w') as f:
                    json.dump(data, f, indent=2)
            elif format_type.lower() == 'csv':
                import csv
                with open(file_path, 'w', newline='') as f:
                    if isinstance(data, dict):
                        writer = csv.writer(f)
                        for key, value in data.items():
                            writer.writerow([key, value])
            else:  # txt
                with open(file_path, 'w') as f:
                    if isinstance(data, dict):
                        for key, value in data.items():
                            f.write(f"{key}: {value}\n")
                    else:
                        f.write(str(data))
            
            return True
            
        except Exception as e:
            logging.error(f"Export failed: {e}")
            return False
    
    def safe_web_browser_launch(self, file_path):
        """Safely launch web browser"""
        try:
            import webbrowser
            webbrowser.open(f"file://{os.path.abspath(file_path)}")
            return True
        except Exception as e:
            logging.error(f"Failed to launch browser: {e}")
            return False
    
    def safe_dialog_show(self, dialog_type, title, message, **kwargs):
        """Safely show dialog"""
        try:
            from tkinter import messagebox
            if dialog_type == 'info':
                messagebox.showinfo(title, message, **kwargs)
            elif dialog_type == 'warning':
                messagebox.showwarning(title, message, **kwargs)
            elif dialog_type == 'error':
                messagebox.showerror(title, message, **kwargs)
            elif dialog_type == 'askyesno':
                return messagebox.askyesno(title, message, **kwargs)
            elif dialog_type == 'askokcancel':
                return messagebox.askokcancel(title, message, **kwargs)
            return True
        except Exception as e:
            logging.error(f"Dialog failed: {e}")
            return False
    
    def get_system_info(self):
        """Get system information for debugging"""
        try:
            import platform
            import sys
            
            info = {
                'platform': platform.platform(),
                'python_version': sys.version,
                'architecture': platform.architecture(),
                'processor': platform.processor(),
                'timestamp': datetime.now().isoformat()
            }
            
            return info
            
        except Exception as e:
            logging.error(f"Failed to get system info: {e}")
            return None
    
    def create_error_report(self, error_info, additional_context=None):
        """Create comprehensive error report"""
        try:
            report = {
                'timestamp': datetime.now().isoformat(),
                'error_info': error_info,
                'system_info': self.get_system_info(),
                'additional_context': additional_context or {}
            }
            
            # Save error report
            report_file = f"logs/error_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            os.makedirs(os.path.dirname(report_file), exist_ok=True)
            
            import json
            with open(report_file, 'w') as f:
                json.dump(report, f, indent=2)
            
            return report_file
            
        except Exception as e:
            logging.error(f"Failed to create error report: {e}")
            return None

# Global error handler instance
error_handler = RobustErrorHandler()

def safe_execute(func, *args, fallback=None, **kwargs):
    """Global safe execute function"""
    return error_handler.safe_execute(func, *args, fallback=fallback, **kwargs)

def safe_import(module_name, fallback_module=None):
    """Global safe import function"""
    return error_handler.safe_import(module_name, fallback_module)

def safe_validate_sequence(sequence):
    """Global sequence validation function"""
    return error_handler.validate_sequence(sequence)

def safe_sequence_analysis(sequence):
    """Global sequence analysis function"""
    return error_handler.safe_sequence_analysis(sequence)
