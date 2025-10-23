# Scrape Web Data with Bright Data, Google Gemini and MCP Automated AI Agent

## 工作流概述

Automated workflow: Scrape Web Data with Bright Data, Google Gemini and MCP Automated AI Agent. This workflow integrates 12 different services: stickyNote, httpRequest, lmChatGoogleGemini, agent, mcpClientTool. It contains 25 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1707_Manual_Stickynote_Automate_Webhook.json`
- **工作流名称**: Scrape Web Data with Bright Data, Google Gemini and MCP Automated AI Agent
- **触发方式**: 手动触发
- **节点数量**: 15 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **N8N Nodes Mcp.Mcp Client**
- **N8N Nodes Mcp.Mcp Client Tool**
- **No Op**

## 工作流结构

- **功能节点**: 15 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 20 个连接

### 节点列表

#### 主要功能节点

1. **AI Agent** (`noOp`)
   - Bright Data Web Scraping Agent
2. **When clicking ‘Test workflow’** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
3. **MCP Client list all tools for Bright Data** (`n8n-nodes-mcp.mcpClient`)
   - This mcpClient node performs automated tasks as part of the workflow.
4. **MCP Client List all tools** (`n8n-nodes-mcp.mcpClientTool`)
   - This mcpClientTool node performs automated tasks as part of the workflow.
5. **MCP Client Bright Data Web Scraper** (`n8n-nodes-mcp.mcpClient`)
   - Scrape a single webpage URL with advanced options for content extraction and get back the results in MarkDown language.
   - 操作: executeTool
6. **Webhook for web scraper** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
7. **Set the URLs** (`set`)
   - This set node performs automated tasks as part of the workflow.
8. **MCP Client to Scrape as Markdown** (`n8n-nodes-mcp.mcpClientTool`)
   - Scrape a single webpage URL with advanced options for content extraction and get back the results in MarkDown language.
   - 操作: executeTool
9. **MCP Client to Scrape as HTML** (`n8n-nodes-mcp.mcpClientTool`)
   - Scrape a single webpage URL with advanced options for content extraction and get back the results in HTML.
   - 操作: executeTool
10. **Google Gemini Chat Model for AI Agent** (`noOp`)
   - This lmChatGoogleGemini node performs automated tasks as part of the workflow.
11. **Simple Memory** (`noOp`)
   - This memoryBufferWindow node performs automated tasks as part of the workflow.
12. **Webhook for Web Scraper AI Agent** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
13. **Set the URL with the Webhook URL and data format** (`set`)
   - This set node performs automated tasks as part of the workflow.
14. **Create a binary data** (`function`)
   - This function node performs automated tasks as part of the workflow.
15. **Write the scraped content to disk** (`readWriteFile`)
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

- **创建时间**: 2025-09-29T07:07:50.113632
- **更新时间**: 2025-09-29T07:07:50.113654
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
