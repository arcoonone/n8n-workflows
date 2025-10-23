# Microsoft Outlook AI Email Assistant

## 工作流概述

Automated workflow: Microsoft Outlook AI Email Assistant. This workflow integrates 15 different services: microsoftOutlook, stickyNote, markdown, airtable, scheduleTrigger. It contains 29 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1551_Mondaycom_Schedule_Send_Scheduled.json`
- **工作流名称**: Microsoft Outlook AI Email Assistant
- **触发方式**: 手动触发, 定时触发, 定时触发
- **节点数量**: 20 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Airtable**
- **Microsoft Outlook**
- **Monday Com**
- **No Op**

## 工作流结构

- **功能节点**: 20 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 1 个连接

### 节点列表

#### 主要功能节点

1. **When clicking ‘Test workflow’** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
2. **Microsoft Outlook23** (`microsoftOutlook`)
   - This microsoftOutlook node performs automated tasks as part of the workflow.
   - 操作: getAll
3. **OpenAI Chat Model** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
4. **Set Category** (`microsoftOutlook`)
   - This microsoftOutlook node performs automated tasks as part of the workflow.
   - 操作: update
5. **Structured Output Parser** (`noOp`)
   - This outputParserStructured node performs automated tasks as part of the workflow.
6. **If Node** (`if`)
   - This if node performs automated tasks as part of the workflow.
7. **Set Importance** (`microsoftOutlook`)
   - This microsoftOutlook node performs automated tasks as part of the workflow.
   - 操作: update
8. **AI: Analyse Email** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
9. **Check Mail Schedule Trigger** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
10. **Update Contacts Schedule Trigger** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
11. **Monday.com - Get Contacts** (`mondayCom`)
   - This mondayCom node performs automated tasks as part of the workflow.
   - 操作: getAll
   - 资源: boardItem
12. **Airtable - Contacts** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: upsert
13. **Convert to Markdown** (`markdown`)
   - Converts the body of the email to markdown
14. **Email Messages** (`set`)
   - Set email fields
15. **Rules** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: search
16. **Categories** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: search
17. **Delete Rules** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: search
18. **Contact** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: search
19. **Loop Over Items** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
20. **Merge** (`merge`)
   - This merge node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:50.986407
- **更新时间**: 2025-09-29T07:07:50.986445
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
