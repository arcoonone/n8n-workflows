# Google Maps FULL

## 工作流概述

Automated workflow: Google Maps FULL. This workflow integrates 12 different services: stickyNote, httpRequest, toolSerpApi, agent, stopAndError. It contains 26 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1964_HTTP_Aggregate_Automation_Webhook.json`
- **工作流名称**: Google Maps FULL
- **触发方式**: 自动触发
- **节点数量**: 14 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Google Sheets**
- **No Op**

## 工作流结构

- **功能节点**: 14 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 30 个连接

### 节点列表

#### 主要功能节点

1. **Trigger - When User Sends Message** (`noOp`)
   - This chatTrigger node performs automated tasks as part of the workflow.
2. **AI Agent - Lead Collection** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
3. **GPT-4o - Generate & Process Requests** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
4. **Memory - Track Recent Context** (`noOp`)
   - This memoryBufferWindow node performs automated tasks as part of the workflow.
5. **Tool - Scrape Google Maps Business Data** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
6. **Fallback - Enrich with Google Search** (`noOp`)
   - This toolSerpApi node performs automated tasks as part of the workflow.
7. **Tool - Crawl Business Website** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
8. **Trigger - On Subworkflow Start** (`executeWorkflowTrigger`)
   - This executeWorkflowTrigger node performs automated tasks as part of the workflow.
9. **Scrape Google Maps (via Apify)** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
10. **Save Extracted Data to Google Sheets** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: append
11. **Aggregate Business Listings** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
12. **Scrape Website Content (via Apify)** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
13. **Save Website Data to Google Sheets** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: append
14. **Aggregate Website Content** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:47.027944
- **更新时间**: 2025-09-29T07:07:47.027955
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
