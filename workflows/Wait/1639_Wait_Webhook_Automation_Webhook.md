# Resume Screening & Behavioral Interviews with Gemini, Elevenlabs, & Notion ATS copy

## 工作流概述

Automated workflow: Resume Screening & Behavioral Interviews with Gemini, Elevenlabs, & Notion ATS copy. This workflow integrates 20 different services: notionTool, stickyNote, merge, extractFromFile, wait. It contains 77 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1639_Wait_Webhook_Automation_Webhook.json`
- **工作流名称**: Resume Screening & Behavioral Interviews with Gemini, Elevenlabs, & Notion ATS copy
- **触发方式**: Webhook触发, 自动触发, 自动触发, 自动触发
- **节点数量**: 33 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Google Drive**
- **Google Sheets**
- **No Op**
- **Notion**
- **Notion Tool**

## 工作流结构

- **功能节点**: 33 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 24 个连接

### 节点列表

#### 主要功能节点

1. **Merge** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
2. **Structured Output Parser** (`noOp`)
   - This outputParserStructured node performs automated tasks as part of the workflow.
3. **HR Expert** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.
4. **Upload CV** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
5. **Extract Resume** (`extractFromFile`)
   - This extractFromFile node performs automated tasks as part of the workflow.
   - 操作: pdf
6. **Applicant Summary** (`noOp`)
   - This chainSummarization node performs automated tasks as part of the workflow.
7. **Job Description Summary** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.
8. **Applicant Qualifications** (`noOp`)
   - This informationExtractor node performs automated tasks as part of the workflow.
9. **Applicant Personal Data** (`noOp`)
   - This informationExtractor node performs automated tasks as part of the workflow.
10. **Application Data** (`set`)
   - This set node performs automated tasks as part of the workflow.
11. **ElevenLabs Web Hook** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
12. **ai_convo_items** (`set`)
   - This set node performs automated tasks as part of the workflow.
13. **Extract_Audio** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
14. **Filter_Notion_db** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
15. **AI Agent** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
16. **Link Audio in Notion** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: update
   - 资源: databasePage
17. **Resume URL** (`set`)
   - This set node performs automated tasks as part of the workflow.
18. **Get Applicant Record** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: getAll
   - 资源: databasePage
19. **Embed Resume in Notion** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: update
   - 资源: databasePage
20. **Wait** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
21. **Application Form 1 of 3** (`formTrigger`)
   - This formTrigger node performs automated tasks as part of the workflow.
22. **Application Form 2 of 3** (`formTrigger`)
   - This formTrigger node performs automated tasks as part of the workflow.
23. **Application form 3 of 3** (`formTrigger`)
   - This formTrigger node performs automated tasks as part of the workflow.
24. **Get Job Description** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: getAll
   - 资源: databasePage
25. **Job Description Mapping** (`set`)
   - This set node performs automated tasks as part of the workflow.
26. **Applicant Data Backup** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: append
27. **Create Applicant Record** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 资源: databasePage
28. **Upload Audio to Drive** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
29. **Google Gemini** (`noOp`)
   - This lmChatGoogleGemini node performs automated tasks as part of the workflow.
30. **Evaluation Criteria** (`notionTool`)
   - This notionTool node performs automated tasks as part of the workflow.
   - 操作: getAll
   - 资源: databasePage
31. **Applicant Record** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: getAll
   - 资源: databasePage
32. **Update_Applicant_Record** (`notion`)
   - This notion node performs automated tasks as part of the workflow.
   - 操作: update
   - 资源: databasePage
33. **Google Gemini Model** (`noOp`)
   - This lmChatGoogleGemini node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:59.496650
- **更新时间**: 2025-09-29T07:07:59.496658
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
