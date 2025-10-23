# LinkedIn Leads Scraping & Enrichment (Main)

## 工作流概述

Automated workflow: LinkedIn Leads Scraping & Enrichment (Main). This workflow integrates 13 different services: stickyNote, formTrigger, httpRequest, googleSheetsTrigger, scheduleTrigger. It contains 112 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1146_Splitout_Code_Automation_Webhook.json`
- **工作流名称**: LinkedIn Leads Scraping & Enrichment (Main)
- **触发方式**: 自动触发, 自动触发, 自动触发, 定时触发, 自动触发, 自动触发, 自动触发, 定时触发, 定时触发, 自动触发
- **节点数量**: 56 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Google Sheets**
- **Google Sheets Trigger**
- **No Op**

## 工作流结构

- **功能节点**: 56 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 88 个连接

### 节点列表

#### 主要功能节点

1. **On form submission** (`formTrigger`)
   - This formTrigger node performs automated tasks as part of the workflow.
2. **Split Out** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
3. **Google Sheets Trigger** (`googleSheetsTrigger`)
   - This googleSheetsTrigger node performs automated tasks as part of the workflow.
4. **OpenAI1** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
5. **Google Sheets Trigger2** (`googleSheetsTrigger`)
   - This googleSheetsTrigger node performs automated tasks as part of the workflow.
6. **Clean Data** (`set`)
   - This set node performs automated tasks as part of the workflow.
7. **Add Leads to Google Sheet** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: append
8. **Add Linkedin Username** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update
9. **Get Pending Username Row** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
10. **Add Email Address** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update
11. **Mark Invalid Email** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update
12. **Schedule Trigger** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
13. **Get Email from Apollo** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
14. **Confirm Email Validity** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
15. **Get Pending Email Statuses** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
16. **Google Sheets Trigger3** (`googleSheetsTrigger`)
   - This googleSheetsTrigger node performs automated tasks as part of the workflow.
17. **Get Profile Posts** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
18. **Get About Profile** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
19. **Get Pending About and Posts Rows** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
20. **Clean Profile Data** (`code`)
   - This code node performs automated tasks as part of the workflow.
21. **Google Sheets Trigger4** (`googleSheetsTrigger`)
   - This googleSheetsTrigger node performs automated tasks as part of the workflow.
22. **Get Pending About and Posts Rows1** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
23. **Clean Posts Data** (`code`)
   - This code node performs automated tasks as part of the workflow.
24. **Google Sheets Trigger5** (`googleSheetsTrigger`)
   - This googleSheetsTrigger node performs automated tasks as part of the workflow.
25. **Schedule Trigger2** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
26. **get invalid email rows** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
27. **update_to_pending** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update
28. **get_failed_profile_summary_rows** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
29. **update_to_pending1** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update
30. **Schedule Trigger3** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
31. **get_failed_posts_summary_rows1** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
32. **Posts AI Summarizer** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
33. **AI Profile Summarizer** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
34. **Update Profile Summary** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update
35. **Update Posts Summary** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update
36. **Get Completely Enriched Profiles** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
37. **update_to_unscraped** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update
38. **Append to Enriched Leads Database** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: appendOrUpdate
39. **update status to failed** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update
40. **Google Sheets** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update
41. **Stringify Profile Data1** (`code`)
   - This code node performs automated tasks as part of the workflow.
42. **Stringify Posts Data** (`code`)
   - This code node performs automated tasks as part of the workflow.
43. **Generate Leads with Apollo.io** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
44. **Google Sheets Trigger6** (`googleSheetsTrigger`)
   - This googleSheetsTrigger node performs automated tasks as part of the workflow.
45. **Get Pending About and Posts Rows2** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
46. **Clean Profile Data1** (`code`)
   - This code node performs automated tasks as part of the workflow.
47. **Stringify Data2** (`code`)
   - This code node performs automated tasks as part of the workflow.
48. **AI Profile Summarizer1** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
49. **Update Profile Summary1** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update
50. **Stringify Data3** (`code`)
   - This code node performs automated tasks as part of the workflow.
51. **Posts AI Summarizer1** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
52. **Get About Profile2** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
53. **Clean Profile Data2** (`code`)
   - This code node performs automated tasks as part of the workflow.
54. **Merge** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
55. **update status to failed1** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update
56. **If email is valid** (`if`)
   - This if node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:53.608258
- **更新时间**: 2025-09-29T07:07:53.608279
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
