# Brand Content Extract, Summarize & Sentiment Analysis with Bright Data

## 工作流概述

Automated workflow: Brand Content Extract, Summarize & Sentiment Analysis with Bright Data. This workflow integrates 11 different services: stickyNote, httpRequest, lmChatGoogleGemini, readWriteFile, chainLlm. It contains 37 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `2001_Manual_Stickynote_Automation_Webhook.json`
- **工作流名称**: Brand Content Extract, Summarize & Sentiment Analysis with Bright Data
- **触发方式**: 手动触发
- **节点数量**: 18 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Http Request**
- **No Op**

## 工作流结构

- **功能节点**: 18 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 42 个连接

### 节点列表

#### 主要功能节点

1. **When clicking ‘Test workflow’** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
2. **Markdown to Textual Data Extractor** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.
3. **Set URL and Bright Data Zone** (`set`)
   - This set node performs automated tasks as part of the workflow.
4. **AI Sentiment Analyzer with the structured response** (`noOp`)
   - This informationExtractor node performs automated tasks as part of the workflow.
5. **Initiate a Webhook Notification for Markdown to Textual Data Extraction** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
6. **Initiate a Webhook Notification for AI Sentiment Analyzer** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
7. **Google Gemini Chat Model for Summary** (`noOp`)
   - This lmChatGoogleGemini node performs automated tasks as part of the workflow.
8. **Google Gemini Chat Model for Data Extract** (`noOp`)
   - This lmChatGoogleGemini node performs automated tasks as part of the workflow.
9. **Google Gemini Chat Model for Sentiment Analyzer** (`noOp`)
   - This lmChatGoogleGemini node performs automated tasks as part of the workflow.
10. **Initiate a Webhook Notification for Summarization** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
11. **Perform Bright Data Web Request** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
12. **Summarize Content** (`noOp`)
   - This chainSummarization node performs automated tasks as part of the workflow.
13. **Create a binary data for textual data** (`function`)
   - This function node performs automated tasks as part of the workflow.
14. **Create a binary data for sentiment analysis** (`function`)
   - This function node performs automated tasks as part of the workflow.
15. **Write the AI Sentiment analysis file to disk** (`readWriteFile`)
   - This readWriteFile node performs automated tasks as part of the workflow.
   - 操作: write
16. **Write the textual file to disk** (`readWriteFile`)
   - This readWriteFile node performs automated tasks as part of the workflow.
   - 操作: write
17. **Create a binary data for summary** (`function`)
   - This function node performs automated tasks as part of the workflow.
18. **Write the summary file to disk** (`readWriteFile`)
   - This readWriteFile node performs automated tasks as part of the workflow.
   - 操作: write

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

- **创建时间**: 2025-09-29T07:07:50.743067
- **更新时间**: 2025-09-29T07:07:50.743108
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
