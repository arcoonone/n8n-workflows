# Enrich Company Data from Google Sheet with OpenAI Agent and Scraper Tool

## 工作流概述

Automated workflow: Enrich Company Data from Google Sheet with OpenAI Agent and Scraper Tool. This workflow integrates 13 different services: webhook, stickyNote, httpRequest, markdown, splitInBatches. It contains 20 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1694_Webhook_HTTP_Automation_Webhook.json`
- **工作流名称**: Enrich Company Data from Google Sheet with OpenAI Agent and Scraper Tool
- **触发方式**: 自动触发, Webhook触发
- **节点数量**: 12 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Google Sheets**
- **No Op**

## 工作流结构

- **功能节点**: 12 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 21 个连接

### 节点列表

#### 主要功能节点

1. **Structured Output Parser** (`noOp`)
   - This outputParserStructured node performs automated tasks as part of the workflow.
2. **OpenAI Chat Model** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
3. **Get rows from Google Sheet** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
4. **Call n8n workflow  : Scrape companies homepage content** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
5. **Update Company's Row on Google Sheet** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update
6. **ScrapingBee : Scrape company's homepage data ** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
7. **Tool called from Agent** (`executeWorkflowTrigger`)
   - This executeWorkflowTrigger node performs automated tasks as part of the workflow.
8. **Loop Over Items** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
9. **AI Agent** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
10. **Set company url** (`set`)
   - This set node performs automated tasks as part of the workflow.
11. **HTML to Markdown** (`markdown`)
   - This markdown node performs automated tasks as part of the workflow.
12. **Webhook** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:08:01.345370
- **更新时间**: 2025-09-29T07:08:01.345417
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
