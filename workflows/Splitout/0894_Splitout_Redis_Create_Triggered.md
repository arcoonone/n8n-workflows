# Set Workflow

## 工作流概述

Automated workflow: Set Workflow. This workflow integrates 19 different services: stickyNote, switch, redis, executeWorkflow, lmChatOpenAi. It contains 47 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0894_Splitout_Redis_Create_Triggered.json`
- **工作流名称**: Set Workflow
- **触发方式**: 自动触发
- **节点数量**: 36 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **N8N**
- **No Op**
- **Redis**

## 工作流结构

- **功能节点**: 36 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 1 个连接

### 节点列表

#### 主要功能节点

1. **Simplify Workflows** (`set`)
   - This set node performs automated tasks as part of the workflow.
2. **When Executed by Another Workflow** (`executeWorkflowTrigger`)
   - This executeWorkflowTrigger node performs automated tasks as part of the workflow.
3. **Operations** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
4. **Get MCP-tagged Workflows** (`n8n`)
   - This n8n node performs automated tasks as part of the workflow.
5. **Filter Matching Ids** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
6. **Store In Memory** (`redis`)
   - This redis node performs automated tasks as part of the workflow.
   - 操作: set
7. **AddTool Success** (`set`)
   - This set node performs automated tasks as part of the workflow.
8. **Get Memory** (`redis`)
   - This redis node performs automated tasks as part of the workflow.
   - 操作: get
9. **Split Out** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
10. **Filter Matching IDs** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
11. **Store In Memory1** (`redis`)
   - This redis node performs automated tasks as part of the workflow.
   - 操作: set
12. **Remove Tool Success** (`set`)
   - This set node performs automated tasks as part of the workflow.
13. **Convert to JSON** (`set`)
   - This set node performs automated tasks as part of the workflow.
14. **listTools Success** (`set`)
   - This set node performs automated tasks as part of the workflow.
15. **Get MCP-tagged Workflows1** (`n8n`)
   - This n8n node performs automated tasks as part of the workflow.
16. **Simplify Workflows1** (`set`)
   - This set node performs automated tasks as part of the workflow.
17. **listTools Success1** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
18. **Get Parameters** (`set`)
   - This set node performs automated tasks as part of the workflow.
19. **executeTool Result** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
20. **AI Agent** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
21. **When chat message received** (`noOp`)
   - This chatTrigger node performs automated tasks as part of the workflow.
22. **MCP Client** (`noOp`)
   - This mcpClientTool node performs automated tasks as part of the workflow.
23. **Simple Memory** (`noOp`)
   - This memoryBufferWindow node performs automated tasks as part of the workflow.
24. **Convert to JSON1** (`set`)
   - This set node performs automated tasks as part of the workflow.
25. **Has Workflow Available?** (`if`)
   - This if node performs automated tasks as part of the workflow.
26. **Workflow Exists?** (`if`)
   - This if node performs automated tasks as part of the workflow.
27. **N8N Workflows MCP Server** (`noOp`)
   - This mcpTrigger node performs automated tasks as part of the workflow.
28. **Add Workflow** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
29. **RemoveWorkflow** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
30. **List Workflows** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
31. **SearchWorkflows** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
32. **ExecuteWorkflow** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
33. **Execute Workflow with PassThrough Variables** (`executeWorkflow`)
   - This executeWorkflow node performs automated tasks as part of the workflow.
34. **OpenAI Chat Model** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
35. **Is Empty Array?** (`if`)
   - This if node performs automated tasks as part of the workflow.
36. **Delete Key** (`redis`)
   - This redis node performs automated tasks as part of the workflow.
   - 操作: delete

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

- **创建时间**: 2025-09-29T07:07:53.428302
- **更新时间**: 2025-09-29T07:07:53.428313
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
