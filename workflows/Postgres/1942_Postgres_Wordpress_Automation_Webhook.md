# RAG & GenAI App With WordPress Content

## 工作流概述

Automated workflow: RAG & GenAI App With WordPress Content. This workflow integrates 24 different services: stickyNote, scheduleTrigger, merge, switch, lmChatOpenAi. It contains 63 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1942_Postgres_Wordpress_Automation_Webhook.json`
- **工作流名称**: RAG & GenAI App With WordPress Content
- **触发方式**: 手动触发, Webhook触发, 定时触发
- **节点数量**: 45 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 工作流结构

- **功能节点**: 45 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 31 个连接

### 节点列表

#### 主要功能节点

1. **When clicking ‘Test workflow’** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
2. **Embeddings OpenAI** (`noOp`)
   - This embeddingsOpenAi node performs automated tasks as part of the workflow.
3. **Default Data Loader** (`noOp`)
   - This documentDefaultDataLoader node performs automated tasks as part of the workflow.
4. **Token Splitter** (`noOp`)
   - This textSplitterTokenSplitter node performs automated tasks as part of the workflow.
5. **Embeddings OpenAI1** (`noOp`)
   - This embeddingsOpenAi node performs automated tasks as part of the workflow.
6. **OpenAI Chat Model** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
7. **Postgres Chat Memory** (`noOp`)
   - This memoryPostgresChat node performs automated tasks as part of the workflow.
8. **Respond to Webhook** (`respondToWebhook`)
   - This respondToWebhook node performs automated tasks as part of the workflow.
9. **Set fields** (`set`)
   - This set node performs automated tasks as part of the workflow.
10. **Embeddings OpenAI2** (`noOp`)
   - This embeddingsOpenAi node performs automated tasks as part of the workflow.
11. **Default Data Loader1** (`noOp`)
   - This documentDefaultDataLoader node performs automated tasks as part of the workflow.
12. **Token Splitter1** (`noOp`)
   - This textSplitterTokenSplitter node performs automated tasks as part of the workflow.
13. **Markdown1** (`markdown`)
   - This markdown node performs automated tasks as part of the workflow.
14. **Postgres** (`postgres`)
   - This postgres node performs automated tasks as part of the workflow.
   - 操作: executeQuery
15. **Aggregate** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
16. **Aggregate1** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
17. **Aggregate2** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
18. **Wordpress - Get all posts** (`wordpress`)
   - This wordpress node performs automated tasks as part of the workflow.
   - 操作: getAll
19. **Wordpress - Get all pages** (`wordpress`)
   - This wordpress node performs automated tasks as part of the workflow.
   - 操作: getAll
   - 资源: page
20. **Set fields1** (`set`)
   - This set node performs automated tasks as part of the workflow.
21. **Filter - Only published &  unprotected content** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
22. **HTML To Markdown** (`markdown`)
   - This markdown node performs automated tasks as part of the workflow.
23. **Supabase - Store workflow execution** (`supabase`)
   - This supabase node performs automated tasks as part of the workflow.
24. **Every 30 seconds** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
25. **Wordpress - Get posts modified after last workflow execution** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
26. **Wordpress - Get posts modified after last workflow execution1** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
27. **Set fields2** (`set`)
   - This set node performs automated tasks as part of the workflow.
28. **Filter - Only published and unprotected content** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
29. **Loop Over Items** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
30. **Set fields3** (`set`)
   - This set node performs automated tasks as part of the workflow.
31. **Set fields4** (`set`)
   - This set node performs automated tasks as part of the workflow.
32. **Store documents on Supabase** (`noOp`)
   - This vectorStoreSupabase node performs automated tasks as part of the workflow.
33. **Store workflow execution id and timestamptz** (`supabase`)
   - This supabase node performs automated tasks as part of the workflow.
34. **Aggregate documents** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
35. **Postgres - Create documents table** (`postgres`)
   - This postgres node performs automated tasks as part of the workflow.
   - 操作: executeQuery
36. **Postgres - Create workflow execution history table** (`postgres`)
   - This postgres node performs automated tasks as part of the workflow.
   - 操作: executeQuery
37. **Merge Wordpress Posts and Pages** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
38. **Merge retrieved WordPress posts and pages** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
39. **Postgres - Filter on existing documents** (`postgres`)
   - This postgres node performs automated tasks as part of the workflow.
   - 操作: executeQuery
40. **Supabase - Delete row if documents exists** (`supabase`)
   - This supabase node performs automated tasks as part of the workflow.
   - 操作: delete
41. **Switch** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
42. **When chat message received** (`noOp`)
   - This chatTrigger node performs automated tasks as part of the workflow.
43. **Supabase - Retrieve documents from chatinput** (`noOp`)
   - This vectorStoreSupabase node performs automated tasks as part of the workflow.
44. **AI Agent** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
45. **Supabase Vector Store** (`noOp`)
   - This vectorStoreSupabase node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:51.438668
- **更新时间**: 2025-09-29T07:07:51.438736
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
