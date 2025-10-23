# ✨🔪 Advanced AI Powered Document Parsing & Text Extraction with Llama Parse

## 工作流概述

Automated workflow: ✨🔪 Advanced AI Powered Document Parsing & Text Extraction with Llama Parse. This workflow integrates 18 different services: textClassifier, webhook, stickyNote, httpRequest, telegram. It contains 73 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1904_Telegram_Limit_Process_Webhook.json`
- **工作流名称**: ✨🔪 Advanced AI Powered Document Parsing & Text Extraction with Llama Parse
- **触发方式**: Webhook触发, 自动触发
- **节点数量**: 34 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Gmail**
- **Gmail Trigger**
- **Google Drive**
- **Google Sheets**
- **Http Request**
- **No Op**
- **Telegram**

## 工作流结构

- **功能节点**: 34 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 40 个连接

### 节点列表

#### 主要功能节点

1. **Webhook** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
2. **Gmail** (`gmail`)
   - This gmail node performs automated tasks as part of the workflow.
   - 操作: getAll
3. **Gmail Trigger** (`gmailTrigger`)
   - This gmailTrigger node performs automated tasks as part of the workflow.
4. **Limit** (`limit`)
   - This limit node performs automated tasks as part of the workflow.
5. **Get Message** (`gmail`)
   - This gmail node performs automated tasks as part of the workflow.
   - 操作: get
6. **Parse Document with LlamaParse** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
7. **Summarize Email** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.
8. **gpt-4o-mini** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
9. **Save LlamaParse ID and Summary to Google Sheets** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: appendOrUpdate
10. **Save Document to Google Drive** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
11. **Extract Invoice Details as JSON** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.
12. **gpt-4o-mini1** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
13. **gpt-4o-mini2** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
14. **Update Google Sheet by LlamaParse ID** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update
15. **Invoice Details** (`set`)
   - This set node performs automated tasks as part of the workflow.
16. **Prepare Message** (`set`)
   - This set node performs automated tasks as part of the workflow.
17. **Send Invoice Details as Telegram Message** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
18. **gpt-4o-mini3** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
19. **Send Document Summary as Telegram Message** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
20. **Summarize Document** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.
21. **Classify Parsed Document** (`noOp`)
   - This textClassifier node performs automated tasks as part of the workflow.
22. **Get Parsed Markdown** (`set`)
   - This set node performs automated tasks as part of the workflow.
23. **Prepare Data** (`set`)
   - This set node performs automated tasks as part of the workflow.
24. **HTTP Request** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
25. **Is there an Email Attachement** (`if`)
   - This if node performs automated tasks as part of the workflow.
26. **Aggregate** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
27. **Edit Fields** (`set`)
   - This set node performs automated tasks as part of the workflow.
28. **Merge Email Processing** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
29. **Merge** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
30. **If Supported File Extensions** (`if`)
   - This if node performs automated tasks as part of the workflow.
31. **No Operation, do nothing** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
32. **No Operation, do nothing1** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
33. **Save Summarized Document to Google Drive** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 操作: createFromText
34. **Save Parsed Document to Google Drive** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 操作: createFromText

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

- **创建时间**: 2025-09-29T07:07:57.784137
- **更新时间**: 2025-09-29T07:07:57.784158
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
