# Test Webhooks in n8n Without Changing WEBHOOK_URL (PostBin & BambooHR Example)

## 工作流概述

Automated workflow: Test Webhooks in n8n Without Changing WEBHOOK_URL (PostBin & BambooHR Example). This workflow integrates 20 different services: stickyNote, merge, outputParserAutofixing, lmChatOpenAi, postBin. It contains 73 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1977_Wait_Splitout_Automation_Webhook.json`
- **工作流名称**: Test Webhooks in n8n Without Changing WEBHOOK_URL (PostBin & BambooHR Example)
- **触发方式**: 手动触发
- **节点数量**: 34 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Bamboo Hr**
- **Http Request**
- **No Op**
- **Slack**

## 工作流结构

- **功能节点**: 34 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 57 个连接

### 节点列表

#### 主要功能节点

1. **When clicking ‘Test workflow’** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
2. **Merge** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
3. **Create Bin** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
4. **GET Bin** (`postBin`)
   - This postBin node performs automated tasks as part of the workflow.
   - 操作: get
5. **Format url for webhook** (`set`)
   - This set node performs automated tasks as part of the workflow.
6. **GET most recent request** (`postBin`)
   - This postBin node performs automated tasks as part of the workflow.
   - 操作: removeFirst
   - 资源: request
7. **MOCK request** (`postBin`)
   - This postBin node performs automated tasks as part of the workflow.
   - 操作: send
   - 资源: request
8. **Create Bin1** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
9. **GET Bin1** (`postBin`)
   - This postBin node performs automated tasks as part of the workflow.
   - 操作: get
10. **Format url for webhook1** (`set`)
   - This set node performs automated tasks as part of the workflow.
11. **SET BambooHR subdomain** (`set`)
   - This set node performs automated tasks as part of the workflow.
12. **Split out fields** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
13. **Combine fields to monitor** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
14. **Format payload for BambooHR webhook** (`set`)
   - This set node performs automated tasks as part of the workflow.
15. **Create webhook in BambooHR** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
16. **Create dummy data for employees** (`debugHelper`)
   - This debugHelper node performs automated tasks as part of the workflow.
17. **Keep only new employee fields** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
18. **GET all possible fields to monitor in BambooHR** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
19. **Register and test webhook** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
20. **Check BambooHR for calls to webhook** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
21. **Create employee records with dummy data** (`bambooHr`)
   - This bambooHr node performs automated tasks as part of the workflow.
22. **Split out employees** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
23. **Format displayName** (`set`)
   - This set node performs automated tasks as part of the workflow.
24. **OpenAI Chat Model** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
25. **Auto-fixing Output Parser** (`noOp`)
   - This outputParserAutofixing node performs automated tasks as part of the workflow.
26. **OpenAI Chat Model1** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
27. **Structured Output Parser** (`noOp`)
   - This outputParserStructured node performs automated tasks as part of the workflow.
28. **Basic LLM Chain** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.
29. **Combine employees into list** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
30. **Pluralize key** (`renameKeys`)
   - This renameKeys node performs automated tasks as part of the workflow.
31. **Welcome employees on Slack** (`slack`)
   - This slack node performs automated tasks as part of the workflow.
32. **DELETE BambooHR webhook** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
33. **GET most recent request1** (`postBin`)
   - This postBin node performs automated tasks as part of the workflow.
   - 操作: removeFirst
   - 资源: request
34. **Wait 60 + 1 seconds for webhook to fire** (`wait`)
   - This wait node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:59.776736
- **更新时间**: 2025-09-29T07:07:59.776753
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
