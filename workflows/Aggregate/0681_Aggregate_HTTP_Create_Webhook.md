# Lmchatopenai Workflow

## 工作流概述

Automated workflow: Lmchatopenai Workflow. This workflow integrates 16 different services: stickyNote, httpRequest, airtable, agent, merge. It contains 58 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0681_Aggregate_HTTP_Create_Webhook.json`
- **工作流名称**: Lmchatopenai Workflow
- **触发方式**: 自动触发
- **节点数量**: 30 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Airtable**
- **Http Request**
- **No Op**

## 工作流结构

- **功能节点**: 30 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 73 个连接

### 节点列表

#### 主要功能节点

1. **OpenAI Chat Model** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
2. **AI Agent** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
3. **Window Buffer Memory** (`noOp`)
   - This memoryBufferWindow node performs automated tasks as part of the workflow.
4. **When chat message received** (`noOp`)
   - This chatTrigger node performs automated tasks as part of the workflow.
5. **Execute Workflow Trigger** (`executeWorkflowTrigger`)
   - This executeWorkflowTrigger node performs automated tasks as part of the workflow.
6. **Response** (`set`)
   - This set node performs automated tasks as part of the workflow.
7. **Switch** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
8. **Aggregate** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
9. **Aggregate1** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
10. **Merge** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
11. **Aggregate2** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
12. **If1** (`if`)
   - This if node performs automated tasks as part of the workflow.
13. **Response1** (`set`)
   - This set node performs automated tasks as part of the workflow.
14. **Search records** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
15. **Process data with code** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
16. **Create map image** (`noOp`)
   - This toolCode node performs automated tasks as part of the workflow.
17. **Get list of bases** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
18. **Get base schema** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
19. **Get Bases** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 资源: base
20. **Get Base/Tables schema** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: getSchema
   - 资源: base
21. **If filter description exists** (`if`)
   - This if node performs automated tasks as part of the workflow.
22. **Airtable - Search records** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
23. **OpenAI - Generate search filter** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
24. **Set schema and prompt** (`set`)
   - This set node performs automated tasks as part of the workflow.
25. **Upload file to get link** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
26. **OpenAI - Download File** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
27. **OpenAI - Get messages** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
28. **OpenAI - Run assistant** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
29. **OpenAI - Send message** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
30. **OpenAI - Create thread** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:41.906369
- **更新时间**: 2025-09-29T07:07:41.906448
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
