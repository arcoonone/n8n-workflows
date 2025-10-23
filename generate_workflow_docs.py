#!/usr/bin/env python3
"""
Generate markdown documentation for all n8n workflow JSON files.
Creates a .md file with the same name as each .json file in the same directory.
"""

import json
import os
import re
from pathlib import Path
from typing import Dict, List, Set, Tuple


def get_trigger_type(nodes: List[Dict]) -> str:
    """Determine the trigger type from workflow nodes."""
    trigger_types = []
    for node in nodes:
        node_type = node.get('type', '').lower()
        if 'trigger' in node_type or 'webhook' in node_type or 'cron' in node_type:
            if 'manual' in node_type:
                trigger_types.append('手动触发')
            elif 'webhook' in node_type:
                trigger_types.append('Webhook触发')
            elif 'cron' in node_type or 'schedule' in node_type:
                trigger_types.append('定时触发')
            else:
                trigger_types.append('自动触发')
    return ', '.join(trigger_types) if trigger_types else '未知触发方式'


def format_service_name(raw_name: str) -> str:
    """Convert node type to a human-readable service name."""
    name = raw_name.replace('n8n-nodes-base.', '')
    name = re.sub(r'[_-]+', ' ', name)
    name = re.sub(r'(?<=[a-z0-9])([A-Z])', r' \1', name)
    return name.strip().title() if name else raw_name


def get_integrations(nodes: List[Dict]) -> List[str]:
    """Extract integration/service names from nodes based on credential usage."""
    integrations: Set[str] = set()
    for node in nodes:
        credentials = node.get('credentials')
        if not credentials:
            continue
        node_type = node.get('type', '')
        if not node_type:
            continue
        integrations.add(format_service_name(node_type))
    return sorted(integrations)


def get_node_summary(nodes: List[Dict]) -> Dict:
    """Analyze nodes and return summary information."""
    summary = {
        'total': 0,
        'functional': 0,
        'documentation': 0,
        'error_handling': 0,
        'by_type': {}
    }
    
    for node in nodes:
        node_type = node.get('type', '').lower()
        node_name = node.get('name', '')
        
        summary['total'] += 1
        
        # Count documentation nodes
        if 'stickynote' in node_type or 'documentation' in node_name.lower():
            summary['documentation'] += 1
        # Count error handling nodes
        elif 'stopanderror' in node_type or 'error' in node_name.lower():
            summary['error_handling'] += 1
        # Count functional nodes
        else:
            summary['functional'] += 1
            
        # Count by type
        clean_type = node_type.replace('n8n-nodes-base.', '')
        summary['by_type'][clean_type] = summary['by_type'].get(clean_type, 0) + 1
    
    return summary


def extract_workflow_purpose(workflow_data: Dict) -> str:
    """Extract or infer the workflow's purpose."""
    # Try to get description from workflow metadata
    description = workflow_data.get('description', '')
    if description and len(description) > 10:
        return description
    
    # Try to get it from notes
    notes = workflow_data.get('notes', '')
    if notes and len(notes) > 10:
        return notes
    
    # Try to extract from workflow name
    name = workflow_data.get('name', '')
    if name:
        return f"自动化工作流：{name}"
    
    return "此工作流处理数据并执行自动化任务"


def generate_markdown_content(json_file_path: Path, workflow_data: Dict) -> str:
    """Generate markdown documentation content for a workflow."""
    
    # Extract workflow information
    workflow_name = workflow_data.get('name', json_file_path.stem)
    nodes = workflow_data.get('nodes', [])
    connections = workflow_data.get('connections', {})
    tags = workflow_data.get('tags', [])
    meta = workflow_data.get('meta', {})
    settings = workflow_data.get('settings', {})
    
    # Analyze workflow
    trigger_type = get_trigger_type(nodes)
    integrations = get_integrations(nodes)
    node_summary = get_node_summary(nodes)
    purpose = extract_workflow_purpose(workflow_data)
    
    # Build markdown content
    md_content = f"""# {workflow_name}

## 工作流概述

{purpose}

## 基本信息

- **文件名**: `{json_file_path.name}`
- **工作流名称**: {workflow_name}
- **触发方式**: {trigger_type}
- **节点数量**: {node_summary['functional']} 个功能节点
- **状态**: {meta.get('status', '未知').upper()}
"""

    # Add category if available
    if meta.get('category'):
        md_content += f"- **分类**: {meta.get('category')}\n"
    
    # Add tags if available
    if tags:
        md_content += f"- **标签**: {', '.join(tags)}\n"
    
    md_content += "\n"
    
    # Add integration section
    if integrations:
        md_content += "## 集成服务\n\n"
        md_content += "此工作流集成了以下服务：\n\n"
        for integration in integrations:
            md_content += f"- **{integration}**\n"
        md_content += "\n"
    
    # Add workflow structure
    md_content += "## 工作流结构\n\n"
    md_content += f"- **功能节点**: {node_summary['functional']} 个\n"
    md_content += f"- **错误处理**: {'✅ 已配置' if node_summary['error_handling'] > 0 else '❌ 未配置'}\n"
    md_content += f"- **文档说明**: {'✅ 包含' if node_summary['documentation'] > 0 else '❌ 无'}\n"
    
    # Connection count
    connection_count = sum(len(v.get('main', [])) for v in connections.values())
    md_content += f"- **节点连接**: {connection_count} 个连接\n\n"
    
    # Add node details
    md_content += "### 节点列表\n\n"
    
    # Group nodes by type
    functional_nodes = []
    for node in nodes:
        node_type = node.get('type', '').lower()
        node_name = node.get('name', '')
        if ('stickynote' not in node_type and 
            'documentation' not in node_name.lower() and
            'error' not in node_name.lower()):
            functional_nodes.append(node)
    
    if functional_nodes:
        md_content += "#### 主要功能节点\n\n"
        for i, node in enumerate(functional_nodes, 1):
            node_name = node.get('name', '未命名节点')
            node_type = node.get('type', '').replace('n8n-nodes-base.', '')
            node_notes = node.get('notes', '')
            
            md_content += f"{i}. **{node_name}** (`{node_type}`)\n"
            if node_notes and len(node_notes) > 10:
                md_content += f"   - {node_notes}\n"
            
            # Add operation details if available
            params = node.get('parameters', {})
            if params.get('operation'):
                md_content += f"   - 操作: {params['operation']}\n"
            if params.get('resource'):
                md_content += f"   - 资源: {params['resource']}\n"
    
    md_content += "\n"
    
    # Add settings information
    if settings:
        md_content += "## 工作流配置\n\n"
        if settings.get('timezone'):
            md_content += f"- **时区**: {settings['timezone']}\n"
        if settings.get('executionTimeout'):
            md_content += f"- **执行超时**: {settings['executionTimeout']}秒\n"
        if settings.get('retryOnFail'):
            md_content += f"- **失败重试**: {'✅ 启用' if settings['retryOnFail'] else '❌ 禁用'}\n"
            if settings.get('retryCount'):
                md_content += f"  - 重试次数: {settings['retryCount']}\n"
        md_content += "\n"
    
    # Add usage instructions
    md_content += """## 使用说明

### 前置要求

1. 确保已安装 n8n 工作流自动化工具
2. 配置所需的集成服务凭证
3. 检查并更新工作流中的环境变量

### 配置步骤

1. **导入工作流**: 将此 JSON 文件导入到 n8n 中
2. **配置凭证**: 为所有集成节点配置相应的 API 凭证
3. **测试执行**: 在测试模式下运行工作流，验证各节点功能
4. **激活工作流**: 确认无误后激活工作流投入使用

### 注意事项

- 请确保所有 API 凭证已正确配置
- 建议先在测试环境中验证工作流
- 定期检查工作流执行日志，及时发现问题
- 根据实际需求调整节点参数和连接逻辑

"""
    
    # Add metadata section
    if meta:
        md_content += "## 元数据\n\n"
        if meta.get('createdAt'):
            md_content += f"- **创建时间**: {meta['createdAt']}\n"
        if meta.get('updatedAt'):
            md_content += f"- **更新时间**: {meta['updatedAt']}\n"
        if meta.get('versionId'):
            md_content += f"- **版本**: {meta['versionId']}\n"
        if meta.get('owner'):
            md_content += f"- **所有者**: {meta['owner']}\n"
        md_content += "\n"
    
    # Add footer
    md_content += """---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
"""
    
    return md_content


def process_workflow_file(json_file_path: Path) -> bool:
    """Process a single workflow JSON file and generate its markdown documentation."""
    try:
        # Read JSON file
        with open(json_file_path, 'r', encoding='utf-8') as f:
            workflow_data = json.load(f)
        
        # Generate markdown content
        md_content = generate_markdown_content(json_file_path, workflow_data)
        
        # Write markdown file
        md_file_path = json_file_path.with_suffix('.md')
        with open(md_file_path, 'w', encoding='utf-8') as f:
            f.write(md_content)
        
        print(f"✅ Generated: {md_file_path.relative_to(Path.cwd())}")
        return True
        
    except json.JSONDecodeError as e:
        print(f"❌ JSON parsing error in {json_file_path}: {e}")
        return False
    except Exception as e:
        print(f"❌ Error processing {json_file_path}: {e}")
        return False


def main():
    """Main function to process all workflow files."""
    # Get workflows directory
    project_root = Path(__file__).parent
    workflows_dir = project_root / 'workflows'
    
    if not workflows_dir.exists():
        print(f"❌ Workflows directory not found: {workflows_dir}")
        return
    
    # Find all JSON files
    json_files = list(workflows_dir.rglob('*.json'))
    
    print(f"Found {len(json_files)} workflow JSON files")
    print("=" * 80)
    
    # Process each file
    success_count = 0
    error_count = 0
    
    for json_file in json_files:
        if process_workflow_file(json_file):
            success_count += 1
        else:
            error_count += 1
    
    # Print summary
    print("=" * 80)
    print(f"\n✅ Successfully generated: {success_count} files")
    if error_count > 0:
        print(f"❌ Failed: {error_count} files")
    print(f"\nTotal processed: {len(json_files)} workflow files")


if __name__ == '__main__':
    main()
