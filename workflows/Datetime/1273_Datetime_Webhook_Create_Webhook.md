# AI-Generated Summary Block for WordPress Posts - with OpenAI, WordPress, Google Sheets & Slack

## 工作流概述

Automated workflow: AI-Generated Summary Block for WordPress Posts - with OpenAI, WordPress, Google Sheets & Slack. This workflow integrates 18 different services: textClassifier, webhook, stickyNote, httpRequest, markdown. It contains 41 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1273_Datetime_Webhook_Create_Webhook.json`
- **工作流名称**: AI-Generated Summary Block for WordPress Posts - with OpenAI, WordPress, Google Sheets & Slack
- **触发方式**: 手动触发, Webhook触发, 定时触发
- **节点数量**: 21 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Google Sheets**
- **Http Request**
- **No Op**
- **Slack**
- **Webhook**
- **Wordpress**

## 工作流结构

- **功能节点**: 21 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 23 个连接

### 节点列表

#### 主要功能节点

1. **When clicking ‘Test workflow’** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
2. **Text Classifier** (`noOp`)
   - This textClassifier node performs automated tasks as part of the workflow.
3. **OpenAI Chat Model** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
4. **Loop Over Items** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
5. **If Node** (`if`)
   - This if node performs automated tasks as part of the workflow.
6. **Webhook** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
7. **Schedule Trigger** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
8. **Wordpress - Update Post** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
9. **Google Sheets - Get rows** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
10. **HTML to Markdown** (`markdown`)
   - This markdown node performs automated tasks as part of the workflow.
11. **OpenAI** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
12. **Google Sheets - Add Row** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: append
13. **Slack - Notify Channel** (`slack`)
   - This slack node performs automated tasks as part of the workflow.
14. **Set fields - From Webhook input** (`set`)
   - This set node performs automated tasks as part of the workflow.
15. **Date & Time - Substract** (`dateTime`)
   - This dateTime node performs automated tasks as part of the workflow.
   - 操作: subtractFromDate
16. **Set fields - Prepare data for Gsheets & Slack** (`set`)
   - This set node performs automated tasks as part of the workflow.
17. **WordPress - Get Post2** (`wordpress`)
   - This wordpress node performs automated tasks as part of the workflow.
   - 操作: get
18. **No Operation, do nothing** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
19. **WordPress - Get Last Posts** (`wordpress`)
   - This wordpress node performs automated tasks as part of the workflow.
   - 操作: getAll
20. **WordPress - Get Post1** (`wordpress`)
   - This wordpress node performs automated tasks as part of the workflow.
   - 操作: get
21. **WordPress - Get All Posts** (`wordpress`)
   - This wordpress node performs automated tasks as part of the workflow.
   - 操作: getAll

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

- **创建时间**: 2025-09-29T07:07:44.208514
- **更新时间**: 2025-09-29T07:07:44.208534
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
