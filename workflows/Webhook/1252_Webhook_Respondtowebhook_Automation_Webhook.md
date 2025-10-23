# AI Agent to chat with you Search Console Data, using OpenAI and Postgres

## 工作流概述

Automated workflow: AI Agent to chat with you Search Console Data, using OpenAI and Postgres. This workflow integrates 13 different services: webhook, stickyNote, httpRequest, agent, memoryPostgresChat. It contains 39 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1252_Webhook_Respondtowebhook_Automation_Webhook.json`
- **工作流名称**: AI Agent to chat with you Search Console Data, using OpenAI and Postgres
- **触发方式**: Webhook触发, Webhook触发, 自动触发
- **节点数量**: 16 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Http Request**
- **No Op**
- **Webhook**

## 工作流结构

- **功能节点**: 16 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 37 个连接

### 节点列表

#### 主要功能节点

1. **Postgres Chat Memory** (`noOp`)
   - This memoryPostgresChat node performs automated tasks as part of the workflow.
2. **OpenAI Chat Model** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
3. **Set fields** (`set`)
   - This set node performs automated tasks as part of the workflow.
4. **Webhook - ChatInput** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
5. **Respond to Webhook** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
6. **Call Search Console Tool** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
7. **Tool calling** (`executeWorkflowTrigger`)
   - This executeWorkflowTrigger node performs automated tasks as part of the workflow.
8. **Switch** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
9. **Set fields - Consruct API CALL** (`set`)
   - This set node performs automated tasks as part of the workflow.
10. **Set fields - Create searchConsoleDataArray** (`set`)
   - This set node performs automated tasks as part of the workflow.
11. **Set fields - Create searchConsoleDataArray 2** (`set`)
   - This set node performs automated tasks as part of the workflow.
12. **Search Console - Get Custom Insights** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
13. **## Search Console - Get List of Properties** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
14. **Array aggregation - response to AI Agent** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
15. **Array aggregation - response to AI Agent1** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
16. **AI Agent** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:08:01.060671
- **更新时间**: 2025-09-29T07:08:01.060688
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
