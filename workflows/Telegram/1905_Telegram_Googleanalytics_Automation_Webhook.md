# Online Marketing Weekly Report

## 工作流概述

Automated workflow: Online Marketing Weekly Report. This workflow integrates 17 different services: stickyNote, httpRequest, facebookGraphApi, telegram, code. It contains 68 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1905_Telegram_Googleanalytics_Automation_Webhook.json`
- **工作流名称**: Online Marketing Weekly Report
- **触发方式**: 定时触发, 自动触发
- **节点数量**: 46 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Email Send**
- **Facebook Graph Api**
- **Google Analytics**
- **Http Request**
- **No Op**
- **Telegram**

## 工作流结构

- **功能节点**: 46 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 52 个连接

### 节点列表

#### 主要功能节点

1. **Schedule Trigger** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
2. **OpenAI Chat Model** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
3. **Google_Ads** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
4. **Meta_Ads** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
5. **Analytics_Domain_1** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
6. **Analytics_Domain_3** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
7. **Analytics_Domain_2** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
8. **Analytics_Domain_4** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
9. **Analytics_Domain_5** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
10. **Execute Workflow Trigger** (`executeWorkflowTrigger`)
   - This executeWorkflowTrigger node performs automated tasks as part of the workflow.
11. **Calculator** (`noOp`)
   - This toolCalculator node performs automated tasks as part of the workflow.
12. **Calculator1** (`noOp`)
   - This toolCalculator node performs automated tasks as part of the workflow.
13. **Calculator3** (`noOp`)
   - This toolCalculator node performs automated tasks as part of the workflow.
14. **Call Google Analytics data: Last 7 days** (`googleAnalytics`)
   - This googleAnalytics node performs automated tasks as part of the workflow.
15. **Call Google Analytics data: Last 7 days (previous year)** (`googleAnalytics`)
   - This googleAnalytics node performs automated tasks as part of the workflow.
16. **Calculation same period previous year** (`code`)
   - This code node performs automated tasks as part of the workflow.
17. **Format data input (previous year)** (`code`)
   - This code node performs automated tasks as part of the workflow.
18. **Format data input (current year)** (`code`)
   - This code node performs automated tasks as part of the workflow.
19. **Assign data from input (current year)** (`set`)
   - This set node performs automated tasks as part of the workflow.
20. **Summarize input (current year)** (`summarize`)
   - This summarize node performs automated tasks as part of the workflow.
21. **Assign input (previous year)** (`set`)
   - This set node performs automated tasks as part of the workflow.
22. **Summarize input (previous year)** (`summarize`)
   - This summarize node performs automated tasks as part of the workflow.
23. **Calculate date format for Google Ads request (last 7 days)** (`code`)
   - This code node performs automated tasks as part of the workflow.
24. **Call Google Ads Data: Last 7 days** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
25. **Call Google Ads Data: Last 7 days (previous year)** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
26. **Call Meta Ads Data: Last 7 days** (`facebookGraphApi`)
   - This facebookGraphApi node performs automated tasks as part of the workflow.
27. **Call Meta Ads Data: Last 7 days (previous year)** (`facebookGraphApi`)
   - This facebookGraphApi node performs automated tasks as part of the workflow.
28. **Summarize Meta input (current year)** (`summarize`)
   - This summarize node performs automated tasks as part of the workflow.
29. **Assign Meta data from input (current year)** (`set`)
   - This set node performs automated tasks as part of the workflow.
30. **Assign Meta data input (previous year)** (`set`)
   - This set node performs automated tasks as part of the workflow.
31. **Summarize Meta data input (previous year)** (`summarize`)
   - This summarize node performs automated tasks as part of the workflow.
32. **Format all Meta data for LLM** (`code`)
   - This code node performs automated tasks as part of the workflow.
33. **Processing for Google Ads report** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
34. **Format all Google data for LLM** (`code`)
   - This code node performs automated tasks as part of the workflow.
35. **Assign Google Analytics data input (current year)** (`set`)
   - This set node performs automated tasks as part of the workflow.
36. **Summarize Google Analytics input (current year)** (`summarize`)
   - This summarize node performs automated tasks as part of the workflow.
37. **Calculate date format for meta ads request s** (`code`)
   - This code node performs automated tasks as part of the workflow.
38. **Calculation same period previous year1** (`code`)
   - This code node performs automated tasks as part of the workflow.
39. **Assign Google Analytics data input (previous year)** (`set`)
   - This set node performs automated tasks as part of the workflow.
40. **Summarize Google Analytics input (previous year)** (`summarize`)
   - This summarize node performs automated tasks as part of the workflow.
41. **Send mail report** (`emailSend`)
   - This emailSend node performs automated tasks as part of the workflow.
42. **Processing for Meta Ads Report** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
43. **Processing for Google Analytics Report** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
44. **Processing for Telegram Report** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
45. **Weekly Report Agent** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
46. **Send Telegram report** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:57.779992
- **更新时间**: 2025-09-29T07:07:57.780004
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
