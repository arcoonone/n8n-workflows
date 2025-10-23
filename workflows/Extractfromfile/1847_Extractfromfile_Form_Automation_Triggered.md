# HR Job Posting and Evaluation with AI

## 工作流概述

Automated workflow: HR Job Posting and Evaluation with AI. This workflow integrates 16 different services: stickyNote, formTrigger, airtable, agent, googleDrive. It contains 46 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1847_Extractfromfile_Form_Automation_Triggered.json`
- **工作流名称**: HR Job Posting and Evaluation with AI
- **触发方式**: 自动触发
- **节点数量**: 30 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Airtable**
- **Airtable Tool**
- **Email Send**
- **Google Calendar Tool**
- **Google Drive**
- **No Op**

## 工作流结构

- **功能节点**: 30 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 17 个连接

### 节点列表

#### 主要功能节点

1. **On form submission** (`formTrigger`)
   - This formTrigger node performs automated tasks as part of the workflow.
2. **Airtable** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: create
3. **Upload CV to google drive** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
4. **applicant details** (`set`)
   - This set node performs automated tasks as part of the workflow.
5. **download CV** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 操作: download
6. **Extract from File** (`extractFromFile`)
   - This extractFromFile node performs automated tasks as part of the workflow.
   - 操作: pdf
7. **AI Agent** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
8. **OpenAI Chat Model** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
9. **Airtable1** (`airtableTool`)
   - This airtableTool node performs automated tasks as part of the workflow.
   - 操作: search
10. **Structured Output Parser** (`noOp`)
   - This outputParserStructured node performs automated tasks as part of the workflow.
11. **shortlisted?** (`if`)
   - This if node performs automated tasks as part of the workflow.
12. **Rejected** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: update
13. **Potential Hire** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: update
14. **Airtable2** (`airtableTool`)
   - This airtableTool node performs automated tasks as part of the workflow.
   - 操作: search
15. **generate questionnaires** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
16. **questionnaires** (`form`)
   - This form node performs automated tasks as part of the workflow.
17. **update questionnaires** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: update
18. **job_posting** (`airtableTool`)
   - This airtableTool node performs automated tasks as part of the workflow.
   - 操作: search
19. **candidate_insights** (`airtableTool`)
   - This airtableTool node performs automated tasks as part of the workflow.
20. **Personalize email** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
21. **Edit Fields** (`set`)
   - This set node performs automated tasks as part of the workflow.
22. **Send Email** (`emailSend`)
   - This emailSend node performs automated tasks as part of the workflow.
23. **Book Meeting** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
24. **Google Calendar** (`googleCalendarTool`)
   - This googleCalendarTool node performs automated tasks as part of the workflow.
25. **update phone meeting time** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: update
26. **Screening Questions** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
27. **job_posting1** (`airtableTool`)
   - This airtableTool node performs automated tasks as part of the workflow.
   - 操作: search
28. **candidate_insights1** (`airtableTool`)
   - This airtableTool node performs automated tasks as part of the workflow.
29. **screening questions** (`airtable`)
   - This airtable node performs automated tasks as part of the workflow.
   - 操作: update
30. **Edit Fields1** (`set`)
   - This set node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:44.735690
- **更新时间**: 2025-09-29T07:07:44.735703
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
