# ⚡AI-Powered YouTube Playlist & Video Summarization and Analysis v2

## 工作流概述

Automated workflow: ⚡AI-Powered YouTube Playlist & Video Summarization and Analysis v2. This workflow integrates 24 different services: stickyNote, vectorStoreQdrant, textSplitterRecursiveCharacterTextSplitter, merge, switch. It contains 89 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0971_Limit_Splitout_Automation_Webhook.json`
- **工作流名称**: ⚡AI-Powered YouTube Playlist & Video Summarization and Analysis v2
- **触发方式**: 手动触发
- **节点数量**: 61 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Http Request**
- **No Op**
- **Redis**

## 工作流结构

- **功能节点**: 61 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 38 个连接

### 节点列表

#### 主要功能节点

1. **Manual Trigger** (`manualTrigger`)
2. **Google Gemini Chat Model1** (`noOp`)
   - This lmChatGoogleGemini node performs automated tasks as part of the workflow.
3. **Handle Queries** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
4. **Split Out** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
5. **Summarize & Analyze Transcript** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.
6. **Concatenate** (`summarize`)
   - This summarize node performs automated tasks as part of the workflow.
7. **Split Out1** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
8. **Limit** (`limit`)
   - This limit node performs automated tasks as part of the workflow.
9. **Qdrant Vector Store** (`noOp`)
   - This vectorStoreQdrant node performs automated tasks as part of the workflow.
10. **Recursive Character Text Splitter** (`noOp`)
   - This textSplitterRecursiveCharacterTextSplitter node performs automated tasks as part of the workflow.
11. **Embeddings Google Gemini** (`noOp`)
   - This embeddingsGoogleGemini node performs automated tasks as part of the workflow.
12. **Google Gemini Chat Model2** (`noOp`)
   - This lmChatGoogleGemini node performs automated tasks as part of the workflow.
13. **Embeddings Google Gemini1** (`noOp`)
   - This embeddingsGoogleGemini node performs automated tasks as part of the workflow.
14. **Chat** (`noOp`)
   - This chatTrigger node performs automated tasks as part of the workflow.
15. **Video Titles** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
16. **Merge** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
17. **Edit Fields** (`set`)
   - This set node performs automated tasks as part of the workflow.
18. **AI Agent** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
19. **Google Gemini Chat Model4** (`noOp`)
   - This lmChatGoogleGemini node performs automated tasks as part of the workflow.
20. **Delete Collection** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
21. **Default Data Loader** (`noOp`)
   - This documentDefaultDataLoader node performs automated tasks as part of the workflow.
22. **Chat Buffer Memory** (`noOp`)
   - This memoryBufferWindow node performs automated tasks as part of the workflow.
23. **Full Summary** (`summarize`)
   - This summarize node performs automated tasks as part of the workflow.
24. **Chat Buffer Memory1** (`noOp`)
   - This memoryBufferWindow node performs automated tasks as part of the workflow.
25. **YouTube Transcript** (`n8n-nodes-youtube-transcription-dmr.youtubeTranscripter`)
   - This youtubeTranscripter node performs automated tasks as part of the workflow.
26. **Message Intent** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
27. **Structured Output Parser1** (`noOp`)
   - This outputParserStructured node performs automated tasks as part of the workflow.
28. **Update Context Intent** (`redis`)
   - This redis node performs automated tasks as part of the workflow.
   - 操作: set
29. **Get Previous Context Intent** (`redis`)
   - This redis node performs automated tasks as part of the workflow.
   - 操作: get
30. **Route Message Intent** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
31. **Process Status** (`code`)
   - This code node performs automated tasks as part of the workflow.
32. **Simple Memory** (`noOp`)
   - This memoryBufferWindow node performs automated tasks as part of the workflow.
33. **Simple Memory3** (`noOp`)
   - This memoryBufferWindow node performs automated tasks as part of the workflow.
34. **Google Gemini Chat Model6** (`noOp`)
   - This lmChatGoogleGemini node performs automated tasks as part of the workflow.
35. **Numb of Videos** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
36. **Default Intent** (`code`)
   - This code node performs automated tasks as part of the workflow.
37. **Playlist Limit** (`if`)
   - This if node performs automated tasks as part of the workflow.
38. **Playlist or Video** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
39. **Get Fields for Summary** (`code`)
   - This code node performs automated tasks as part of the workflow.
40. **Update Context Process Done1** (`redis`)
   - This redis node performs automated tasks as part of the workflow.
   - 操作: set
41. **Google Gemini Chat Model8** (`noOp`)
   - This lmChatGoogleGemini node performs automated tasks as part of the workflow.
42. **Playlist HTTP Request** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
43. **YouTube Transcript1** (`n8n-nodes-youtube-transcription-dmr.youtubeTranscripter`)
   - This youtubeTranscripter node performs automated tasks as part of the workflow.
44. **Video HTTP Request** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
45. **Get Title and Desc** (`code`)
   - This code node performs automated tasks as part of the workflow.
46. **Split Out2** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
47. **Concatenate1** (`summarize`)
   - This summarize node performs automated tasks as part of the workflow.
48. **Get Videos** (`code`)
   - This code node performs automated tasks as part of the workflow.
49. **Get Playlist Videos Data** (`code`)
   - This code node performs automated tasks as part of the workflow.
50. **Embeddings Google Gemini2** (`noOp`)
   - This embeddingsGoogleGemini node performs automated tasks as part of the workflow.
51. **Qdrant Vector Store3** (`noOp`)
   - This vectorStoreQdrant node performs automated tasks as part of the workflow.
52. **Answer questions with a vector store** (`noOp`)
   - This toolVectorStore node performs automated tasks as part of the workflow.
53. **Qdrant Vector Store4** (`noOp`)
   - This vectorStoreQdrant node performs automated tasks as part of the workflow.
54. **Answer questions with a vector store1** (`noOp`)
   - This toolVectorStore node performs automated tasks as part of the workflow.
55. **Google Gemini Chat Model** (`noOp`)
   - This lmChatGoogleGemini node performs automated tasks as part of the workflow.
56. **Google Gemini Chat Model3** (`noOp`)
   - This lmChatGoogleGemini node performs automated tasks as part of the workflow.
57. **Qdrant Vector Store2** (`noOp`)
   - This vectorStoreQdrant node performs automated tasks as part of the workflow.
58. **Embeddings Google Gemini4** (`noOp`)
   - This embeddingsGoogleGemini node performs automated tasks as part of the workflow.
59. **If Node** (`if`)
   - This if node performs automated tasks as part of the workflow.
60. **Count Content** (`summarize`)
   - This summarize node performs automated tasks as part of the workflow.
61. **Update Context Intent1** (`redis`)
   - This redis node performs automated tasks as part of the workflow.
   - 操作: set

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

- **创建时间**: 2025-09-29T07:07:47.576435
- **更新时间**: 2025-09-29T07:07:47.576451
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
