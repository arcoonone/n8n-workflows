# mails2notion V2

## 工作流概述

Automated workflow: mails2notion V2. This workflow integrates 15 different services: filter, httpRequest, stickyNote, airtable, code. It contains 42 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1921_Code_Filter_Automation_Webhook.json`
- **工作流名称**: mails2notion V2
- **触发方式**: 自动触发, 手动触发
- **节点数量**: 24 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Airtable**
- **Gmail**
- **Gmail Trigger**
- **No Op**

## 工作流结构

- **功能节点**: 24 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 11 个连接

### 节点列表

#### 主要功能节点

1. **OpenAI Chat Model** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
2. **Calculator** (`noOp`)
   - This toolCalculator node performs automated tasks as part of the workflow.
3. **Structured Output Parser** (`noOp`)
   - This outputParserStructured node performs automated tasks as part of the workflow.
4. **Add Label "Processed"** (`gmail`)
   - This gmail node performs automated tasks as part of the workflow.
   - 操作: addLabels
5. **Active Routes Only** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
6. **Extract Route ID** (`set`)
   - This set node performs automated tasks as part of the workflow.
7. **Deactivate Route** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: update
8. **Send notification about deactivated route** (`gmail`)
   - This gmail node performs automated tasks as part of the workflow.
9. **Send notification about missing route** (`gmail`)
   - This gmail node performs automated tasks as part of the workflow.
10. **Get Route by ID** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: get
11. **Create Notion Page** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
12. **Gmail Trigger** (`gmailTrigger`)
   - This gmailTrigger node performs automated tasks as part of the workflow.
13. **Filter for unprocessed mails** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
14. **When clicking ‘Test workflow’** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
15. **Required labels** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
16. **Globals** (`set`)
   - This set node performs automated tasks as part of the workflow.
17. **No Operation, do nothing** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
18. **Format Notion Page Blocks** (`code`)
   - This code node performs automated tasks as part of the workflow.
19. **Get all labels** (`gmail`)
   - This gmail node performs automated tasks as part of the workflow.
   - 资源: label
20. **Structured Output Parser1** (`noOp`)
   - This outputParserStructured node performs automated tasks as part of the workflow.
21. **Calculator1** (`noOp`)
   - This toolCalculator node performs automated tasks as part of the workflow.
22. **OpenAI Chat Model1** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
23. **Generate Actionable Task** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
24. **Get Summary & Meta Data** (`noOp`)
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

- **创建时间**: 2025-09-29T07:07:43.851707
- **更新时间**: 2025-09-29T07:07:43.851720
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
