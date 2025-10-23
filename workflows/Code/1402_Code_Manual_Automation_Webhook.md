# LinkedIn Web Scraping with Bright Data MCP Server & Google Gemini

## 工作流概述

Automated workflow: LinkedIn Web Scraping with Bright Data MCP Server & Google Gemini. This workflow integrates 13 different services: stickyNote, httpRequest, code, lmChatGoogleGemini, readWriteFile. It contains 27 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1402_Code_Manual_Automation_Webhook.json`
- **工作流名称**: LinkedIn Web Scraping with Bright Data MCP Server & Google Gemini
- **触发方式**: 手动触发
- **节点数量**: 18 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **N8N Nodes Mcp.Mcp Client**
- **No Op**

## 工作流结构

- **功能节点**: 18 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 21 个连接

### 节点列表

#### 主要功能节点

1. **When clicking ‘Test workflow’** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
2. **Set the URLs** (`set`)
   - This set node performs automated tasks as part of the workflow.
3. **Bright Data MCP Client For LinkedIn Person** (`n8n-nodes-mcp.mcpClient`)
   - Scrape a single webpage URL with advanced options for content extraction and get back the results in MarkDown language.
   - 操作: executeTool
4. **List all tools for Bright Data** (`n8n-nodes-mcp.mcpClient`)
   - This mcpClient node performs automated tasks as part of the workflow.
5. **Bright Data MCP Client For LinkedIn Company** (`n8n-nodes-mcp.mcpClient`)
   - Scrape a single webpage URL with advanced options for content extraction and get back the results in MarkDown language.
   - 操作: executeTool
6. **Set the LinkedIn Company URL** (`set`)
   - This set node performs automated tasks as part of the workflow.
7. **Webhook for LinkedIn Company Web Scraper** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
8. **LinkedIn Data Extractor** (`noOp`)
   - This informationExtractor node performs automated tasks as part of the workflow.
9. **Google Gemini Chat Model** (`noOp`)
   - This lmChatGoogleGemini node performs automated tasks as part of the workflow.
10. **List all available tools for Bright Data** (`n8n-nodes-mcp.mcpClient`)
   - This mcpClient node performs automated tasks as part of the workflow.
11. **Code** (`code`)
   - This code node performs automated tasks as part of the workflow.
12. **Merge** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
13. **Aggregate** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
14. **Create a binary data for LinkedIn person info extract** (`function`)
   - This function node performs automated tasks as part of the workflow.
15. **Write the LinkedIn person info to disk** (`readWriteFile`)
   - This readWriteFile node performs automated tasks as part of the workflow.
   - 操作: write
16. **Create a binary data for LinkedIn company info extract** (`function`)
   - This function node performs automated tasks as part of the workflow.
17. **Write the LinkedIn company info to disk** (`readWriteFile`)
   - This readWriteFile node performs automated tasks as part of the workflow.
   - 操作: write
18. **Webhook for LinkedIn Person Web Scraper** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:43.329304
- **更新时间**: 2025-09-29T07:07:43.329310
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
