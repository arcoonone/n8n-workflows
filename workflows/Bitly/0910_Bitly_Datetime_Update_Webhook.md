# Agent Workflow

## 工作流概述

Automated workflow: Agent Workflow. This workflow integrates 97 different services: vectorStoreInMemory, if, gumroadTrigger, wait, toolSerpApi. It contains 142 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0910_Bitly_Datetime_Update_Webhook.json`
- **工作流名称**: Agent Workflow
- **触发方式**: 自动触发, 自动触发, 自动触发, 自动触发, 自动触发, 自动触发, 自动触发, 定时触发, Webhook触发, 手动触发, 自动触发, 自动触发, 自动触发, Webhook触发
- **节点数量**: 97 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Dropbox**
- **Google Calendar**
- **Google Calendar Tool**
- **Google Drive Trigger**
- **Google Sheets**
- **Google Sheets Tool**
- **N8N Nodes Elevenlabs.Eleven Labs**
- **No Op**

## 工作流结构

- **功能节点**: 97 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 78 个连接

### 节点列表

#### 主要功能节点

1. **AI Agent** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
2. **OpenAI** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
3. **Basic LLM Chain** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.
4. **Information Extractor** (`noOp`)
   - This informationExtractor node performs automated tasks as part of the workflow.
5. **Question and Answer Chain** (`noOp`)
   - This chainRetrievalQa node performs automated tasks as part of the workflow.
6. **Sentiment Analysis** (`noOp`)
   - This sentimentAnalysis node performs automated tasks as part of the workflow.
7. **Summarization Chain** (`noOp`)
   - This chainSummarization node performs automated tasks as part of the workflow.
8. **Text Classifier** (`noOp`)
   - This textClassifier node performs automated tasks as part of the workflow.
9. **Chat Memory Manager** (`noOp`)
   - This memoryManager node performs automated tasks as part of the workflow.
10. **Bitly App** (`bitly`)
   - This bitly node performs automated tasks as part of the workflow.
11. **Dropbox App** (`dropbox`)
   - This dropbox node performs automated tasks as part of the workflow.
   - 操作: download
12. **Gmail App** (`gmail`)
   - This gmail node performs automated tasks as part of the workflow.
13. **Google Calendar App** (`googleCalendar`)
   - This googleCalendar node performs automated tasks as part of the workflow.
14. **Google Docs App** (`googleDocs`)
   - This googleDocs node performs automated tasks as part of the workflow.
   - 操作: get
15. **Google Sheets App** (`googleSheets`)
   - This googleSheets node performs automated tasks as part of the workflow.
   - 操作: append
16. **Pushbullet App** (`pushbullet`)
   - This pushbullet node performs automated tasks as part of the workflow.
17. **YouTube App** (`youTube`)
   - This youTube node performs automated tasks as part of the workflow.
   - 操作: create
   - 资源: playlist
18. **Bluesky App** (`noOp`)
   - This bluesky node performs automated tasks as part of the workflow.
19. **Perplexity App** (`noOp`)
   - This perplexity node performs automated tasks as part of the workflow.
20. **ElevenLabs App** (`n8n-nodes-elevenlabs.elevenLabs`)
   - This elevenLabs node performs automated tasks as part of the workflow.
21. **Reddit App** (`reddit`)
   - This reddit node performs automated tasks as part of the workflow.
22. **Gmail Trigger App** (`gmailTrigger`)
   - This gmailTrigger node performs automated tasks as part of the workflow.
23. **Google Sheets Trigger App** (`googleSheetsTrigger`)
   - This googleSheetsTrigger node performs automated tasks as part of the workflow.
24. **Call n8n Workflow Tool** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
25. **Code Tool** (`noOp`)
   - This toolCode node performs automated tasks as part of the workflow.
26. **HTTP Request1** (`noOp`)
   - This toolHttpRequest node performs automated tasks as part of the workflow.
27. **Calculator** (`noOp`)
   - This toolCalculator node performs automated tasks as part of the workflow.
28. **Postgres** (`postgresTool`)
   - This postgresTool node performs automated tasks as part of the workflow.
29. **Redis** (`redisTool`)
   - This redisTool node performs automated tasks as part of the workflow.
30. **Send Email** (`emailSendTool`)
   - This emailSendTool node performs automated tasks as part of the workflow.
31. **SerpAPI** (`noOp`)
   - This toolSerpApi node performs automated tasks as part of the workflow.
32. **Wikipedia** (`noOp`)
   - This toolWikipedia node performs automated tasks as part of the workflow.
33. **Wolfram Alpha** (`noOp`)
   - This toolWolframAlpha node performs automated tasks as part of the workflow.
34. **gmailTool App** (`gmailTool`)
   - This gmailTool node performs automated tasks as part of the workflow.
35. **googleCalendarTool App** (`googleCalendarTool`)
   - This googleCalendarTool node performs automated tasks as part of the workflow.
36. **googleDocsTool App** (`googleDocsTool`)
   - This googleDocsTool node performs automated tasks as part of the workflow.
37. **googleSheetsTool App** (`googleSheetsTool`)
   - This googleSheetsTool node performs automated tasks as part of the workflow.
38. **Default Data Loader** (`noOp`)
   - This documentDefaultDataLoader node performs automated tasks as part of the workflow.
39. **Auto-fixing Output Parser** (`noOp`)
   - This outputParserAutofixing node performs automated tasks as part of the workflow.
40. **Answer questions with a vector store** (`noOp`)
   - This toolVectorStore node performs automated tasks as part of the workflow.
41. **In-Memory Vector Store** (`noOp`)
   - This vectorStoreInMemory node performs automated tasks as part of the workflow.
42. **Pinecone Vector Store** (`noOp`)
   - This vectorStorePinecone node performs automated tasks as part of the workflow.
43. **Postgres PGVector Store** (`noOp`)
   - This vectorStorePGVector node performs automated tasks as part of the workflow.
44. **Supabase Vector Store** (`noOp`)
   - This vectorStoreSupabase node performs automated tasks as part of the workflow.
45. **Anthropic Chat Model** (`noOp`)
   - This lmChatAnthropic node performs automated tasks as part of the workflow.
46. **Google Gemini Chat Model** (`noOp`)
   - This lmChatGoogleGemini node performs automated tasks as part of the workflow.
47. **OpenAI Chat Model** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
48. **Window Buffer Memory** (`noOp`)
   - This memoryBufferWindow node performs automated tasks as part of the workflow.
49. **Postgres Chat Memory** (`noOp`)
   - This memoryPostgresChat node performs automated tasks as part of the workflow.
50. **Redis Chat Memory** (`noOp`)
   - This memoryRedisChat node performs automated tasks as part of the workflow.
51. **Item List Output Parser** (`noOp`)
   - This outputParserItemList node performs automated tasks as part of the workflow.
52. **Structured Output Parser** (`noOp`)
   - This outputParserStructured node performs automated tasks as part of the workflow.
53. **Embeddings Google Gemini** (`noOp`)
   - This embeddingsGoogleGemini node performs automated tasks as part of the workflow.
54. **Embeddings OpenAI** (`noOp`)
   - This embeddingsOpenAi node performs automated tasks as part of the workflow.
55. **Twitter** (`twitter`)
   - This twitter node performs automated tasks as part of the workflow.
56. **Calendly Trigger** (`calendlyTrigger`)
   - This calendlyTrigger node performs automated tasks as part of the workflow.
57. **Email Trigger (IMAP)** (`emailReadImap`)
   - This emailReadImap node performs automated tasks as part of the workflow.
58. **Google Drive Trigger** (`googleDriveTrigger`)
   - This googleDriveTrigger node performs automated tasks as part of the workflow.
59. **Gumroad Trigger** (`gumroadTrigger`)
   - This gumroadTrigger node performs automated tasks as part of the workflow.
60. **Local File Trigger** (`localFileTrigger`)
   - This localFileTrigger node performs automated tasks as part of the workflow.
61. **On form submission** (`formTrigger`)
   - This formTrigger node performs automated tasks as part of the workflow.
62. **Schedule Trigger** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
63. **Webhook** (`webhook`)
   - This webhook node performs automated tasks as part of the workflow.
64. **When chat message received** (`noOp`)
   - This chatTrigger node performs automated tasks as part of the workflow.
65. **When clicking 'Test workflow'** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
66. **Workflow Input Trigger** (`executeWorkflowTrigger`)
   - This executeWorkflowTrigger node performs automated tasks as part of the workflow.
67. **Gmail Trigger** (`gmailTrigger`)
   - This gmailTrigger node performs automated tasks as part of the workflow.
68. **Google Sheets Trigger** (`googleSheetsTrigger`)
   - This googleSheetsTrigger node performs automated tasks as part of the workflow.
69. **Code** (`code`)
   - This code node performs automated tasks as part of the workflow.
70. **Date & Time** (`dateTime`)
   - This dateTime node performs automated tasks as part of the workflow.
71. **Edit Fields** (`set`)
   - This set node performs automated tasks as part of the workflow.
72. **Filter** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
73. **Limit** (`limit`)
   - This limit node performs automated tasks as part of the workflow.
74. **Remove Duplicates** (`removeDuplicates`)
   - This removeDuplicates node performs automated tasks as part of the workflow.
75. **Split Out** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
76. **Aggregate** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
77. **Merge** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
78. **Summarize** (`summarize`)
   - This summarize node performs automated tasks as part of the workflow.
79. **Convert to File** (`convertToFile`)
   - This convertToFile node performs automated tasks as part of the workflow.
   - 操作: toText
80. **Extract from File** (`extractFromFile`)
   - This extractFromFile node performs automated tasks as part of the workflow.
   - 操作: pdf
81. **HTML** (`html`)
   - This html node performs automated tasks as part of the workflow.
   - 操作: extractHtmlContent
82. **Markdown** (`markdown`)
   - This markdown node performs automated tasks as part of the workflow.
83. **Rename Keys** (`renameKeys`)
   - This renameKeys node performs automated tasks as part of the workflow.
84. **Sort** (`sort`)
   - This sort node performs automated tasks as part of the workflow.
85. **If Node** (`if`)
   - This if node performs automated tasks as part of the workflow.
86. **Loop Over Items** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
87. **Replace Me** (`noOp`)
   - Placeholder node - replace with actual processing node
88. **Execute Workflow** (`executeWorkflow`)
   - This executeWorkflow node performs automated tasks as part of the workflow.
89. **Wait** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
90. **Execute Command** (`executeCommand`)
   - This executeCommand node performs automated tasks as part of the workflow.
91. **HTTP Request** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
92. **Execution Data** (`executionData`)
   - This executionData node performs automated tasks as part of the workflow.
93. **FTP** (`ftp`)
   - This ftp node performs automated tasks as part of the workflow.
94. **Respond to Webhook** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
95. **RSS Read** (`rssFeedRead`)
   - This rssFeedRead node performs automated tasks as part of the workflow.
96. **AI Transform** (`aiTransform`)
   - This aiTransform node performs automated tasks as part of the workflow.
97. **MCP Client** (`noOp`)
   - This mcpClientTool node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:42.254420
- **更新时间**: 2025-09-29T07:07:42.254438
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
