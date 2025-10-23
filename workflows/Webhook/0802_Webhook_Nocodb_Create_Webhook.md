# Webhook Workflow

## 工作流概述

Automated workflow: Webhook Workflow. This workflow integrates 10 different services: webhook, stickyNote, dropbox, merge, switch. It contains 26 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0802_Webhook_Nocodb_Create_Webhook.json`
- **工作流名称**: Webhook Workflow
- **触发方式**: Webhook触发, Webhook触发, Webhook触发
- **节点数量**: 14 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Dropbox**
- **Noco Db**

## 工作流结构

- **功能节点**: 14 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 27 个连接

### 节点列表

#### 主要功能节点

1. **Webhook** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
2. **Dropbox - List watched folder** (`dropbox`)
   - This dropbox node performs automated tasks as part of the workflow.
   - 操作: list
   - 资源: folder
3. **Switch File vs Folder** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
4. **Switch File vs Folder1** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
5. **NocoDB - Get know files to exclude** (`nocoDb`)
   - This nocoDb node performs automated tasks as part of the workflow.
   - 操作: getAll
6. **Merge - Keep only new items** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
7. **Just a quick answer to Dropbox - webhook validation** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
8. **Respond to Dropbox in less than 10sec** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
9. **Dropbox get files** (`dropbox`)
   - This dropbox node performs automated tasks as part of the workflow.
   - 操作: list
   - 资源: folder
10. **NocoDB - Add this file in the table** (`nocoDb`)
   - This nocoDb node performs automated tasks as part of the workflow.
   - 操作: create
11. **set_folder A** (`set`)
   - This set node performs automated tasks as part of the workflow.
12. **set_folder to watch B** (`set`)
   - This set node performs automated tasks as part of the workflow.
13. **Execute Workflow - what i want to do for this folder/file A** (`executeWorkflow`)
   - This executeWorkflow node performs automated tasks as part of the workflow.
14. **Execute Workflow - Something to do for new files** (`executeWorkflow`)
   - This executeWorkflow node performs automated tasks as part of the workflow.

## 工作流配置

- **时区**: UTC
- **执行超时**: 3600秒
- **失败重试**: ✅ 启用
  - 重试次数: 3

## 使用说明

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

## 元数据

- **创建时间**: 2025-09-29T07:08:00.798107
- **更新时间**: 2025-09-29T07:08:00.798123
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
