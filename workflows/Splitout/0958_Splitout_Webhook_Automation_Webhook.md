# LLM Chaining examples

## 工作流概述

Automated workflow: LLM Chaining examples. This workflow integrates 15 different services: webhook, stickyNote, httpRequest, markdown, agent. It contains 44 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0958_Splitout_Webhook_Automation_Webhook.json`
- **工作流名称**: LLM Chaining examples
- **触发方式**: 手动触发, Webhook触发
- **节点数量**: 31 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **No Op**

## 工作流结构

- **功能节点**: 31 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 27 个连接

### 节点列表

#### 主要功能节点

1. **When clicking ‘Test workflow’** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
2. **HTTP Request** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
3. **Markdown** (`markdown`)
   - This markdown node performs automated tasks as part of the workflow.
4. **Anthropic Chat Model** (`noOp`)
   - This lmChatAnthropic node performs automated tasks as part of the workflow.
5. **Anthropic Chat Model1** (`noOp`)
   - This lmChatAnthropic node performs automated tasks as part of the workflow.
6. **Anthropic Chat Model2** (`noOp`)
   - This lmChatAnthropic node performs automated tasks as part of the workflow.
7. **Anthropic Chat Model3** (`noOp`)
   - This lmChatAnthropic node performs automated tasks as part of the workflow.
8. **Merge** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
9. **Simple Memory** (`noOp`)
   - This memoryBufferWindow node performs automated tasks as part of the workflow.
10. **Clean memory** (`noOp`)
   - This memoryManager node performs automated tasks as part of the workflow.
11. **Initial prompts** (`set`)
   - This set node performs automated tasks as part of the workflow.
12. **Split Out** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
13. **Reshape** (`set`)
   - This set node performs automated tasks as part of the workflow.
14. **Anthropic Chat Model4** (`noOp`)
   - This lmChatAnthropic node performs automated tasks as part of the workflow.
15. **Merge2** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
16. **Basic LLM Chain4** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.
17. **Split Out1** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
18. **Anthropic Chat Model5** (`noOp`)
   - This lmChatAnthropic node performs automated tasks as part of the workflow.
19. **Webhook** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
20. **CONNECT ME** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
21. **CONNECT ME1** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
22. **CONNECT ME2** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
23. **Initial prompts1** (`set`)
   - This set node performs automated tasks as part of the workflow.
24. **LLM Chain - Step 1** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.
25. **LLM Chain - Step 2** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.
26. **LLM Chain - Step 3** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.
27. **LLM Chain - Step 4** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.
28. **All LLM steps here - sequentially** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
29. **LLM steps - parallel** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
30. **Merge output with initial prompts** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
31. **Merge output with initial prompts1** (`merge`)
   - This merge node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:53.545241
- **更新时间**: 2025-09-29T07:07:53.545252
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
