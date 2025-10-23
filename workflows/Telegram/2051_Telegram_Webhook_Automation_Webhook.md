# 🤖 Telegram Messaging Agent for Text/Audio/Images

## 工作流概述

Automated workflow: 🤖 Telegram Messaging Agent for Text/Audio/Images. This workflow integrates 13 different services: textClassifier, webhook, stickyNote, httpRequest, convertToFile. It contains 64 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `2051_Telegram_Webhook_Automation_Webhook.json`
- **工作流名称**: 🤖 Telegram Messaging Agent for Text/Audio/Images
- **触发方式**: Webhook触发
- **节点数量**: 28 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **No Op**
- **Telegram**

## 工作流结构

- **功能节点**: 28 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 53 个连接

### 节点列表

#### 主要功能节点

1. **Check User & Chat ID** (`if`)
   - This if node performs automated tasks as part of the workflow.
2. **Listen for Telegram Events** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
3. **Set Webhook Test URL** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
4. **Get Telegram Webhook Info** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
5. **Image Schema** (`set`)
   - This set node performs automated tasks as part of the workflow.
6. **gpt-4o-mini** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
7. **Get Audio File** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
   - 资源: file
8. **Get Image** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
   - 资源: file
9. **Analyze Image** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
   - 操作: analyze
   - 资源: image
10. **Transcribe Recording** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
   - 操作: transcribe
   - 资源: audio
11. **gpt-4o-mini1** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
12. **Test Webhook Status** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
13. **Production Webhook Status** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
14. **Set Webhook Production URL** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
15. **Edit Fields** (`set`)
   - This set node performs automated tasks as part of the workflow.
16. **Audio Task Message** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
17. **Audio Other Message** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
18. **Text Task Message** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
19. **Text Other Message** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
20. **Image Message** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
21. **Convert to Image File** (`convertToFile`)
   - This convertToFile node performs automated tasks as part of the workflow.
   - 操作: toBinary
22. **Extract from File to Base64** (`extractFromFile`)
   - This extractFromFile node performs automated tasks as part of the workflow.
   - 操作: binaryToPropery
23. **Text Classifier Audio** (`noOp`)
   - This textClassifier node performs automated tasks as part of the workflow.
24. **Text Classifier** (`noOp`)
   - This textClassifier node performs automated tasks as part of the workflow.
25. **Telegram Token & Webhooks** (`set`)
   - This set node performs automated tasks as part of the workflow.
26. **Get Webhook Status** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
27. **Validation** (`set`)
   - This set node performs automated tasks as part of the workflow.
28. **Message Router** (`switch`)
   - This switch node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:58.024905
- **更新时间**: 2025-09-29T07:07:58.024959
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
