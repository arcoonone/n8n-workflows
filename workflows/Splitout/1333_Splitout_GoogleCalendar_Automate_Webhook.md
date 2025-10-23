# Gmail Workflow

## 工作流概述

Automated workflow: Gmail Workflow. This workflow integrates 19 different services: stickyNote, scheduleTrigger, merge, switch, lmChatOpenAi. It contains 68 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1333_Splitout_GoogleCalendar_Automate_Webhook.json`
- **工作流名称**: Gmail Workflow
- **触发方式**: 自动触发, 定时触发
- **节点数量**: 43 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Gmail**
- **Google Calendar**
- **Http Request**
- **No Op**
- **Whats App**

## 工作流结构

- **功能节点**: 43 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 14 个连接

### 节点列表

#### 主要功能节点

1. **Get Message Contents** (`gmail`)
   - This gmail node performs automated tasks as part of the workflow.
   - 操作: get
2. **Simplify Emails** (`set`)
   - This set node performs automated tasks as part of the workflow.
3. **Check For Upcoming Meetings** (`googleCalendar`)
   - This googleCalendar node performs automated tasks as part of the workflow.
   - 操作: getAll
4. **OpenAI Chat Model2** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
5. **Extract Attendee Information** (`noOp`)
   - This informationExtractor node performs automated tasks as part of the workflow.
6. **Execute Workflow Trigger** (`executeWorkflowTrigger`)
   - This executeWorkflowTrigger node performs automated tasks as part of the workflow.
7. **OpenAI Chat Model** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
8. **Get Last Correspondence** (`gmail`)
   - This gmail node performs automated tasks as part of the workflow.
   - 操作: getAll
9. **OpenAI Chat Model1** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
10. **OpenAI Chat Model3** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
11. **WhatsApp Business Cloud** (`whatsApp`)
   - This whatsApp node performs automated tasks as part of the workflow.
   - 操作: send
12. **Schedule Trigger** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
13. **Return LinkedIn Success** (`set`)
   - This set node performs automated tasks as part of the workflow.
14. **Return Email Success** (`set`)
   - This set node performs automated tasks as part of the workflow.
15. **Set Route Email** (`set`)
   - This set node performs automated tasks as part of the workflow.
16. **Set Route Linkedin** (`set`)
   - This set node performs automated tasks as part of the workflow.
17. **Router** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
18. **Has Emails?** (`if`)
   - This if node performs automated tasks as part of the workflow.
19. **Sections To List** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
20. **Set LinkedIn Cookie** (`set`)
   - This set node performs automated tasks as part of the workflow.
21. **Attendees to List** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
22. **Merge Attendee with Summaries** (`set`)
   - This set node performs automated tasks as part of the workflow.
23. **Has Email Address?** (`if`)
   - This if node performs automated tasks as part of the workflow.
24. **Has LinkedIn URL?** (`if`)
   - This if node performs automated tasks as part of the workflow.
25. **Get Correspondance** (`executeWorkflow`)
   - This executeWorkflow node performs automated tasks as part of the workflow.
26. **Merge** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
27. **Aggregate Attendees** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
28. **Activities To Array** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
29. **Extract Profile Metadata** (`html`)
   - This html node performs automated tasks as part of the workflow.
   - 操作: extractHtmlContent
30. **Activities To List** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
31. **APIFY Web Scraper** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
32. **Get Activity Details** (`html`)
   - This html node performs automated tasks as part of the workflow.
   - 操作: extractHtmlContent
33. **Get Sections** (`html`)
   - This html node performs automated tasks as part of the workflow.
   - 操作: extractHtmlContent
34. **Get About Section** (`set`)
   - This set node performs automated tasks as part of the workflow.
35. **Get Activity Section** (`set`)
   - This set node performs automated tasks as part of the workflow.
36. **Extract Activities** (`html`)
   - This html node performs automated tasks as part of the workflow.
   - 操作: extractHtmlContent
37. **Merge1** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
38. **Is Scrape Successful?** (`if`)
   - This if node performs automated tasks as part of the workflow.
39. **Extract About** (`html`)
   - This html node performs automated tasks as part of the workflow.
   - 操作: extractHtmlContent
40. **Get LinkedIn Profile & Activity** (`executeWorkflow`)
   - This executeWorkflow node performs automated tasks as part of the workflow.
41. **Correspondance Recap Agent** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.
42. **Attendee Research Agent** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.
43. **LinkedIn Summarizer Agent** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:53.826844
- **更新时间**: 2025-09-29T07:07:53.826861
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
