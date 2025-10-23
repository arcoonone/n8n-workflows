# MCP_SUPABASE_AGENT

## 工作流概述

Automated workflow: MCP_SUPABASE_AGENT. This workflow integrates 6 different services: stickyNote, supabaseTool, mcpTrigger, stopAndError, embeddingsOpenAi. It contains 28 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1947_Stickynote_Supabasetool_Automation_Triggered.json`
- **工作流名称**: MCP_SUPABASE_AGENT
- **触发方式**: 手动触发
- **节点数量**: 24 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **No Op**
- **Supabase Tool**

## 工作流结构

- **功能节点**: 24 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 1 个连接

### 节点列表

#### 主要功能节点

1. **Manual Trigger** (`manualTrigger`)
2. **MCP_SUPABASE** (`noOp`)
   - This mcpTrigger node performs automated tasks as part of the workflow.
3. **RAG** (`noOp`)
   - This vectorStoreSupabase node performs automated tasks as part of the workflow.
4. **Embeddings OpenAI** (`noOp`)
   - This embeddingsOpenAi node performs automated tasks as part of the workflow.
5. **DELETE_ROW_INSCRICOES_CURSOS** (`supabaseTool`)
   - This supabaseTool node performs automated tasks as part of the workflow.
   - 操作: delete
6. **GET_ROW_AGENT_MESSAGE** (`supabaseTool`)
   - This supabaseTool node performs automated tasks as part of the workflow.
   - 操作: get
7. **CREATE_ROW_AGENT_MESSAGE** (`supabaseTool`)
   - This supabaseTool node performs automated tasks as part of the workflow.
8. **DELETE_ROW_AGENT_MESSAGE** (`supabaseTool`)
   - This supabaseTool node performs automated tasks as part of the workflow.
   - 操作: delete
9. **UPDATE_ROW_AGENT_MESSAGE** (`supabaseTool`)
   - This supabaseTool node performs automated tasks as part of the workflow.
   - 操作: update
10. **GET_MANY_ROW_AGENT_MESSAGE** (`supabaseTool`)
   - This supabaseTool node performs automated tasks as part of the workflow.
   - 操作: getAll
11. **CREATE_ROW_AGENT_TASKS** (`supabaseTool`)
   - This supabaseTool node performs automated tasks as part of the workflow.
12. **GET_ROW_AGENT_TASKS** (`supabaseTool`)
   - This supabaseTool node performs automated tasks as part of the workflow.
   - 操作: get
13. **DELETE_ROW_AGENT_TASKS** (`supabaseTool`)
   - This supabaseTool node performs automated tasks as part of the workflow.
   - 操作: delete
14. **UPDATE_ROW_AGENT_TASKS** (`supabaseTool`)
   - This supabaseTool node performs automated tasks as part of the workflow.
   - 操作: update
15. **GET_MANY_ROW_AGENT_TASKS** (`supabaseTool`)
   - This supabaseTool node performs automated tasks as part of the workflow.
   - 操作: getAll
16. **CREATE_ROW_AGENT_STATUS** (`supabaseTool`)
   - This supabaseTool node performs automated tasks as part of the workflow.
17. **GET_ROW_AGENT_STATUS** (`supabaseTool`)
   - This supabaseTool node performs automated tasks as part of the workflow.
   - 操作: get
18. **DELETE_ROW_AGENT_STATUS** (`supabaseTool`)
   - This supabaseTool node performs automated tasks as part of the workflow.
   - 操作: delete
19. **UPDATE_ROW_AGENT_STATUS** (`supabaseTool`)
   - This supabaseTool node performs automated tasks as part of the workflow.
   - 操作: update
20. **GET_MANY_ROW_AGENT_STATUS** (`supabaseTool`)
   - This supabaseTool node performs automated tasks as part of the workflow.
   - 操作: getAll
21. **CREATE_ROW_AGENT_KNOWLEDGE** (`supabaseTool`)
   - This supabaseTool node performs automated tasks as part of the workflow.
22. **GET_ROW_AGENT_KNOWLEDGE** (`supabaseTool`)
   - This supabaseTool node performs automated tasks as part of the workflow.
   - 操作: get
23. **UPDATE_ROW_INSCRICOES_AGENT_KNOWLEDGE** (`supabaseTool`)
   - This supabaseTool node performs automated tasks as part of the workflow.
   - 操作: update
24. **GET_MANY_ROW_AGENT_KNOWLEDGE** (`supabaseTool`)
   - This supabaseTool node performs automated tasks as part of the workflow.
   - 操作: getAll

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

- **创建时间**: 2025-09-29T07:07:55.194088
- **更新时间**: 2025-09-29T07:07:55.194105
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
