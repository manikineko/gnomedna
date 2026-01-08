#!/usr/bin/env python3
"""
Plugin System for Advanced Genome Viewer
Auto-generated configuration and plugin management
"""

import os
import json
import importlib
import inspect
from pathlib import Path
from datetime import datetime

class PluginManager:
    """Manage genome viewer plugins"""
    
    def __init__(self, plugin_dir="plugins"):
        self.plugin_dir = Path(plugin_dir)
        self.plugin_dir.mkdir(exist_ok=True)
        self.plugins = {}
        self.config = self.load_config()
    
    def load_config(self):
        """Load plugin configuration"""
        config_file = self.plugin_dir / "plugin_config.json"
        if config_file.exists():
            with open(config_file, 'r') as f:
                return json.load(f)
        return self.generate_default_config()
    
    def generate_default_config(self):
        """Generate default plugin configuration"""
        default_config = {
            "version": "1.0.0",
            "auto_load": True,
            "plugins": {
                "strain_detector": {
                    "enabled": True,
                    "priority": 1,
                    "config": {
                        "database_path": "medical_strains.json",
                        "confidence_threshold": 0.8,
                        "cache_results": True
                    }
                },
                "mutation_analyzer": {
                    "enabled": True,
                    "priority": 2,
                    "config": {
                        "mutation_rate": 0.01,
                        "detect_snps": True,
                        "detect_indels": True,
                        "report_format": "detailed"
                    }
                },
                "export_manager": {
                    "enabled": True,
                    "priority": 3,
                    "config": {
                        "formats": ["FASTA", "GenBank", "JSON", "CSV", "XML", "VCF"],
                        "compression": False,
                        "metadata_inclusion": True
                    }
                },
                "medical_reporter": {
                    "enabled": True,
                    "priority": 4,
                    "config": {
                        "template": "medical_standard",
                        "include_recommendations": True,
                        "biosafety_level": "BSL-2",
                        "disclaimer": True
                    }
                },
                "performance_monitor": {
                    "enabled": True,
                    "priority": 5,
                    "config": {
                        "monitor_cpu": True,
                        "monitor_memory": True,
                        "alert_threshold": 80,
                        "auto_optimize": True
                    }
                }
            }
        }
        
        config_file = self.plugin_dir / "plugin_config.json"
        with open(config_file, 'w') as f:
            json.dump(default_config, f, indent=2)
        
        return default_config
    
    def create_plugin_template(self, plugin_name):
        """Create a new plugin template"""
        template = f'''#!/usr/bin/env python3
"""
{plugin_name} Plugin for Advanced Genome Viewer
Auto-generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""

from abc import ABC, abstractmethod

class {plugin_name.title()}Plugin(ABC):
    """Plugin template for {plugin_name}"""
    
    def __init__(self, config=None):
        self.config = config or {{}}
        self.name = "{plugin_name}"
        self.version = "1.0.0"
        self.enabled = True
    
    @abstractmethod
    def process(self, data, **kwargs):
        """Process genome data"""
        pass
    
    @abstractmethod
    def get_info(self):
        """Get plugin information"""
        pass
    
    def validate_config(self):
        """Validate plugin configuration"""
        return True
    
    def cleanup(self):
        """Cleanup resources"""
        pass

# Example implementation
class {plugin_name.title()}Implementation({plugin_name.title()}Plugin):
    """Implementation of {plugin_name} plugin"""
    
    def process(self, data, **kwargs):
        """Process genome data"""
        # Add your processing logic here
        return data
    
    def get_info(self):
        """Get plugin information"""
        return {{
            "name": self.name,
            "version": self.version,
            "description": "{plugin_name} plugin for genome analysis",
            "author": "Auto-generated",
            "created": "{datetime.now().isoformat()}"
        }}

# Plugin registration
def register_plugin():
    """Register plugin with the system"""
    return {plugin_name.title()}Implementation

if __name__ == "__main__":
    plugin = register_plugin()()
    print(f"✅ {plugin_name} plugin ready!")
'''
        
        plugin_file = self.plugin_dir / f"{plugin_name}.py"
        with open(plugin_file, 'w') as f:
            f.write(template)
        
        print(f"✅ Plugin template created: {plugin_file}")
        return plugin_file
    
    def load_plugins(self):
        """Load all enabled plugins"""
        for plugin_name, plugin_config in self.config.get("plugins", {}).items():
            if plugin_config.get("enabled", False):
                try:
                    plugin_file = self.plugin_dir / f"{plugin_name}.py"
                    if plugin_file.exists():
                        spec = importlib.util.spec_from_file_location(plugin_name, plugin_file)
                        module = importlib.util.module_from_spec(spec)
                        spec.loader.exec_module(module)
                        
                        if hasattr(module, 'register_plugin'):
                            plugin_class = module.register_plugin()
                            self.plugins[plugin_name] = plugin_class(plugin_config.get("config", {}))
                            print(f"✅ Loaded plugin: {plugin_name}")
                except Exception as e:
                    print(f"❌ Failed to load plugin {plugin_name}: {e}")
    
    def execute_plugins(self, data, plugin_type=None):
        """Execute plugins on data"""
        results = {}
        
        # Sort plugins by priority
        sorted_plugins = sorted(self.plugins.items(), 
                              key=lambda x: self.config["plugins"].get(x[0], {}).get("priority", 999))
        
        for plugin_name, plugin in sorted_plugins:
            try:
                if plugin_type is None or plugin_name.startswith(plugin_type):
                    result = plugin.process(data)
                    results[plugin_name] = result
                    print(f"✅ Executed plugin: {plugin_name}")
            except Exception as e:
                print(f"❌ Plugin {plugin_name} failed: {e}")
                results[plugin_name] = None
        
        return results
    
    def create_all_plugins(self):
        """Create all default plugins"""
        plugins = [
            "strain_detector",
            "mutation_analyzer", 
            "export_manager",
            "medical_reporter",
            "performance_monitor"
        ]
        
        for plugin in plugins:
            plugin_file = self.plugin_dir / f"{plugin}.py"
            if not plugin_file.exists():
                self.create_plugin_template(plugin)
    
    def auto_generate_config(self):
        """Auto-generate optimized configuration"""
        system_info = {
            "cpu_cores": os.cpu_count(),
            "timestamp": datetime.now().isoformat(),
            "optimization_level": "balanced"
        }
        
        optimized_config = self.config.copy()
        optimized_config["system"] = system_info
        
        # Optimize plugin settings based on system
        if system_info["cpu_cores"] >= 8:
            optimized_config["plugins"]["performance_monitor"]["config"]["parallel_processing"] = True
            optimized_config["plugins"]["mutation_analyzer"]["config"]["parallel_analysis"] = True
        
        config_file = self.plugin_dir / "plugin_config.json"
        with open(config_file, 'w') as f:
            json.dump(optimized_config, f, indent=2)
        
        print("✅ Auto-generated optimized configuration")

if __name__ == "__main__":
    manager = PluginManager()
    print("🔌 Plugin System")
    print("=" * 50)
    
    # Create all plugins
    manager.create_all_plugins()
    
    # Auto-generate config
    manager.auto_generate_config()
    
    print("✅ Plugin system ready!")
