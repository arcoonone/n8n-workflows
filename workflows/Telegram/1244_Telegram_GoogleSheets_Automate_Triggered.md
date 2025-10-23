# Telegram ChatBot with multiple sessions

## 工作流概述

Automated workflow: Telegram ChatBot with multiple sessions. This workflow integrates 14 different services: telegramTrigger, stickyNote, telegram, code, agent. It contains 57 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1244_Telegram_GoogleSheets_Automate_Triggered.json`
- **工作流名称**: Telegram ChatBot with multiple sessions
- **触发方式**: 自动触发
- **节点数量**: 31 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Google Sheets**
- **No Op**
- **Telegram**
- **Telegram Trigger**

## 工作流结构

- **功能节点**: 31 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 19 个连接

### 节点列表

#### 主要功能节点

1. **OpenAI Chat Model** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
2. **Simple Memory** (`noOp`)
   - This memoryBufferWindow node performs automated tasks as part of the workflow.
3. **Get message** (`telegramTrigger`)
   - This telegramTrigger node performs automated tasks as part of the workflow.
4. **Command or text?** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
5. **Get session** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
6. **Disable previous session** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update
7. **Set new session** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: append
8. **Session activated** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
9. **Send response** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
10. **Update database** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: append
11. **Summarization Chain** (`noOp`)
   - This chainSummarization node performs automated tasks as part of the workflow.
12. **OpenAI Chat Model1** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
13. **OpenAI Chat Model2** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
14. **Basic LLM Chain** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.
15. **Get message1** (`set`)
   - This set node performs automated tasks as part of the workflow.
16. **Set to expire** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update
17. **Exist?** (`if`)
   - This if node performs automated tasks as part of the workflow.
18. **Telegram** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
19. **Telegram 1** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
20. **Trim resume** (`code`)
   - This code node performs automated tasks as part of the workflow.
21. **Get session1** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
22. **Prompt + Resume** (`code`)
   - This code node performs automated tasks as part of the workflow.
23. **Send summary** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
24. **Get message2** (`set`)
   - This set node performs automated tasks as part of the workflow.
25. **Trim question** (`code`)
   - This code node performs automated tasks as part of the workflow.
26. **Set new current session** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update
27. **Response + Text** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
28. **fullText** (`code`)
   - This code node performs automated tasks as part of the workflow.
29. **Send answer** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
30. **Send current session** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
31. **Telegram Chatbot** (`noOp`)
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

- **创建时间**: 2025-09-29T07:07:56.818961
- **更新时间**: 2025-09-29T07:07:56.818978
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
