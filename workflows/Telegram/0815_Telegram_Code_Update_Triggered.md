# Telegram Workflow

## 工作流概述

Automated workflow: Telegram Workflow. This workflow integrates 16 different services: telegramTrigger, stickyNote, telegram, memoryRedisChat, code. It contains 50 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0815_Telegram_Code_Update_Triggered.json`
- **工作流名称**: Telegram Workflow
- **触发方式**: 自动触发, 自动触发
- **节点数量**: 30 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **No Op**
- **Redis**
- **Telegram**
- **Telegram Trigger**

## 工作流结构

- **功能节点**: 30 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 11 个连接

### 节点列表

#### 主要功能节点

1. **Human Handoff using Send and Wait** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
   - 操作: sendAndWait
2. **Set Interaction to Bot** (`redis`)
   - This redis node performs automated tasks as part of the workflow.
   - 操作: set
3. **Set Interaction to Human** (`redis`)
   - This redis node performs automated tasks as part of the workflow.
   - 操作: set
4. **Get Interaction State** (`redis`)
   - This redis node performs automated tasks as part of the workflow.
   - 操作: get
5. **Model** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
6. **Memory** (`noOp`)
   - This memoryRedisChat node performs automated tasks as part of the workflow.
7. **Handoff Subworkflow** (`executeWorkflowTrigger`)
   - This executeWorkflowTrigger node performs automated tasks as part of the workflow.
8. **Telegram Trigger** (`telegramTrigger`)
   - This telegramTrigger node performs automated tasks as part of the workflow.
9. **Send Response** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
10. **Switch Interaction** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
11. **Information Extractor** (`noOp`)
   - This informationExtractor node performs automated tasks as part of the workflow.
12. **OpenAI Chat Model** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
13. **With Defaults** (`code`)
   - This code node performs automated tasks as part of the workflow.
14. **Has All Criteria?** (`if`)
   - This if node performs automated tasks as part of the workflow.
15. **Onboarding Agent** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
16. **Get Onboarding Chat History** (`redis`)
   - This redis node performs automated tasks as part of the workflow.
   - 操作: get
17. **After Sales Agent** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
18. **Memory1** (`noOp`)
   - This memoryRedisChat node performs automated tasks as part of the workflow.
19. **Model1** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
20. **Handoff Tool** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
21. **Handoff Subworkflow1** (`executeWorkflow`)
   - This executeWorkflow node performs automated tasks as part of the workflow.
22. **Send Response2** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
23. **Memory2** (`noOp`)
   - This memoryRedisChat node performs automated tasks as part of the workflow.
24. **Update Agent Memory** (`noOp`)
   - This memoryManager node performs automated tasks as part of the workflow.
25. **Send Response3** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
26. **Get Canned Response** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
27. **Notify user** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
28. **Memory3** (`noOp`)
   - This memoryRedisChat node performs automated tasks as part of the workflow.
29. **Update Agent Memory1** (`noOp`)
   - This memoryManager node performs automated tasks as part of the workflow.
30. **Continue Conversation** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:56.509751
- **更新时间**: 2025-09-29T07:07:56.509763
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
