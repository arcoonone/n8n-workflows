# HDW Lead Geländewagen

## 工作流概述

Automated workflow: HDW Lead Geländewagen. This workflow integrates 22 different services: stickyNote, scheduleTrigger, hdwWebParserTool, lmChatOpenAi, if. It contains 118 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1955_Wait_Splitout_Automation_Scheduled.json`
- **工作流名称**: HDW Lead Geländewagen
- **触发方式**: 定时触发, 定时触发, 手动触发
- **节点数量**: 71 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Google Sheets**
- **N8N Nodes Hdw.Hdw Linkedin**
- **N8N Nodes Hdw.Hdw Linkedin Management**
- **N8N Nodes Hdw.Hdw Web Parser Tool**
- **No Op**

## 工作流结构

- **功能节点**: 71 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 26 个连接

### 节点列表

#### 主要功能节点

1. **When chat message received** (`noOp`)
   - This chatTrigger node performs automated tasks as part of the workflow.
2. **OpenAI Chat Model** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
3. **Simple Memory** (`noOp`)
   - This memoryBufferWindow node performs automated tasks as part of the workflow.
4. **Structured Output Parser** (`noOp`)
   - For changing limits use "count"
5. **Google Sheets** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: appendOrUpdate
6. **Google Sheets1** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
7. **Google Sheets2** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update
8. **Loop Over Items** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
9. **HDW LinkedIn SN** (`n8n-nodes-hdw.hdwLinkedin`)
   - This hdwLinkedin node performs automated tasks as part of the workflow.
   - 资源: search
10. **HDW Get Company Website** (`n8n-nodes-hdw.hdwLinkedin`)
   - This hdwLinkedin node performs automated tasks as part of the workflow.
   - 资源: company
11. **Google Sheets3** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
12. **Loop Over Items1** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
13. **Google Sheets4** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
14. **HDW Get User Posts** (`n8n-nodes-hdw.hdwLinkedin`)
   - This hdwLinkedin node performs automated tasks as part of the workflow.
   - 操作: getPosts
15. **Aggregate** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
16. **Loop Over Items2** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
17. **Google Sheets5** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update
18. **Google Sheets6** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
19. **Aggregate1** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
20. **Loop Over Items3** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
21. **Google Sheets7** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update
22. **Google Sheets8** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
23. **Aggregate2** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
24. **Loop Over Items4** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
25. **Google Sheets9** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update
26. **HDW Get Company News** (`n8n-nodes-hdw.hdwLinkedin`)
   - This hdwLinkedin node performs automated tasks as part of the workflow.
   - 操作: googleSearch
   - 资源: google
27. **HDW Get Company Posts** (`n8n-nodes-hdw.hdwLinkedin`)
   - This hdwLinkedin node performs automated tasks as part of the workflow.
   - 操作: getCompanyPosts
   - 资源: company
28. **Loop Over Items5** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
29. **Split Out** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
30. **OpenAI Chat Model1** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
31. **Google Sheets10** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update
32. **HDW Site-map** (`n8n-nodes-hdw.hdwWebParserTool`)
   - This hdwWebParserTool node performs automated tasks as part of the workflow.
   - 操作: map
33. **HDW Parser** (`n8n-nodes-hdw.hdwWebParserTool`)
   - This hdwWebParserTool node performs automated tasks as part of the workflow.
34. **Summarise user posts** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
35. **Summarise company news** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
36. **Summarise company posts** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
37. **Summarise company website** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
38. **Google Sheets11** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
39. **Loop Over Items6** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
40. **Google Sheets12** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update
41. **Google Sheets13** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
42. **Sort** (`sort`)
   - This sort node performs automated tasks as part of the workflow.
43. **If2** (`if`)
   - This if node performs automated tasks as part of the workflow.
44. **Limit** (`limit`)
   - max 200 per week
45. **Loop Over Items7** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
46. **Google Sheets14** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update
47. **Google Sheets15** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update
48. **Google Sheets16** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
49. **Google Sheets17** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update
50. **Loop Over Items8** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
51. **HDW LinkedIn Send Message** (`n8n-nodes-hdw.hdwLinkedinManagement`)
   - This hdwLinkedinManagement node performs automated tasks as part of the workflow.
   - 资源: chat
52. **Schedule Trigger** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
53. **Schedule Trigger1** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
54. **When clicking ‘Test workflow’** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
55. **HDW Get LinkedIn Profile Connections** (`n8n-nodes-hdw.hdwLinkedinManagement`)
   - This hdwLinkedinManagement node performs automated tasks as part of the workflow.
   - 操作: getConnections
56. **HDW Send LinkedIn Connection** (`n8n-nodes-hdw.hdwLinkedinManagement`)
   - This hdwLinkedinManagement node performs automated tasks as part of the workflow.
57. **AI Agent: ICP -> LinkedIn search filters** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
58. **Company name is not empty** (`if`)
   - This if node performs automated tasks as part of the workflow.
59. **Website is not empty** (`if`)
   - This if node performs automated tasks as part of the workflow.
60. **Post summary is empty** (`if`)
   - This if node performs automated tasks as part of the workflow.
61. **Company news is empty** (`if`)
   - This if node performs automated tasks as part of the workflow.
62. **Company post is empty** (`if`)
   - This if node performs automated tasks as part of the workflow.
63. **Lead Score is empty** (`if`)
   - This if node performs automated tasks as part of the workflow.
64. **Company Score Analysis** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
65. **Split LinkedIn connections to items** (`code`)
   - This code node performs automated tasks as part of the workflow.
66. **Wait** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
67. **Company name is not empty1** (`if`)
   - This if node performs automated tasks as part of the workflow.
68. **Google Sheets18** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: update
69. **Loop Over Items9** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
70. **HDW Get Company Website1** (`n8n-nodes-hdw.hdwLinkedin`)
   - This hdwLinkedin node performs automated tasks as part of the workflow.
   - 操作: googleSearch
   - 资源: google
71. **Google Sheets19** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:59.727435
- **更新时间**: 2025-09-29T07:07:59.727452
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
