# Workflow stats

## 工作流概述

Automated workflow: Workflow stats. This workflow integrates 16 different services: webhook, stickyNote, code, n8n, merge. It contains 41 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1401_Code_Webhook_Automate_Webhook.json`
- **工作流名称**: Workflow stats
- **触发方式**: 手动触发, 自动触发, Webhook触发, Webhook触发, Webhook触发, Webhook触发
- **节点数量**: 28 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **N8N**

## 工作流结构

- **功能节点**: 28 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 36 个连接

### 节点列表

#### 主要功能节点

1. **When clicking "Test workflow"** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
2. **nodes-section** (`code`)
   - This code node performs automated tasks as part of the workflow.
3. **workflows-section** (`set`)
   - This set node performs automated tasks as part of the workflow.
4. **tags-section** (`code`)
   - This code node performs automated tasks as part of the workflow.
5. **globals-section** (`set`)
   - This set node performs automated tasks as part of the workflow.
6. **Execute Workflow Trigger** (`executeWorkflowTrigger`)
   - This executeWorkflowTrigger node performs automated tasks as part of the workflow.
7. **Convert to XML** (`xml`)
   - This xml node performs automated tasks as part of the workflow.
8. **Create HTML** (`html`)
   - This html node performs automated tasks as part of the workflow.
9. **Move Binary Data** (`moveBinaryData`)
   - This moveBinaryData node performs automated tasks as part of the workflow.
10. **Respond to Webhook** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
11. **Respond to Webhook2** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
12. **Final template** (`set`)
   - This set node performs automated tasks as part of the workflow.
13. **Template elements** (`set`)
   - This set node performs automated tasks as part of the workflow.
14. **Sort-workflows** (`sort`)
   - This sort node performs automated tasks as part of the workflow.
15. **Sort-nodes** (`sort`)
   - This sort node performs automated tasks as part of the workflow.
16. **Sort-tags** (`sort`)
   - This sort node performs automated tasks as part of the workflow.
17. **Aggregate-workflows** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
18. **Aggregate-nodes** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
19. **Aggregate-tags** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
20. **n8n-get-workflows** (`n8n`)
   - This n8n node performs automated tasks as part of the workflow.
21. **Prepare JSON object** (`executeWorkflow`)
   - This executeWorkflow node performs automated tasks as part of the workflow.
22. **get-nodes-via-jmespath** (`set`)
   - This set node performs automated tasks as part of the workflow.
23. **Request HTML dashboard** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
24. **Request xsl template** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
25. **Final-json** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
26. **webhook-section** (`code`)
   - This code node performs automated tasks as part of the workflow.
27. **Sort-whooks** (`sort`)
   - This sort node performs automated tasks as part of the workflow.
28. **Aggregate-whooks** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:43.271592
- **更新时间**: 2025-09-29T07:07:43.271608
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
