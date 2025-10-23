# ✨🩷Automated Social Media Content Publishing Factory + System Prompt Composition

## 工作流概述

Automated workflow: ✨🩷Automated Social Media Content Publishing Factory + System Prompt Composition. This workflow integrates 24 different services: stickyNote, facebookGraphApi, merge, switch, lmChatOpenAi. It contains 126 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1342_Linkedin_Telegram_Automate_Webhook.json`
- **工作流名称**: ✨🩷Automated Social Media Content Publishing Factory + System Prompt Composition
- **触发方式**: 自动触发
- **节点数量**: 56 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Facebook Graph Api**
- **Gmail**
- **Google Docs**
- **Google Drive**
- **Http Request**
- **Linked In**
- **No Op**
- **Telegram**
- **Twitter**

## 工作流结构

- **功能节点**: 56 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 75 个连接

### 节点列表

#### 主要功能节点

1. **When chat message received** (`noOp`)
   - This chatTrigger node performs automated tasks as part of the workflow.
2. **X-Twiter** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
3. **Instagram** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
4. **Window Buffer Memory** (`noOp`)
   - This memoryBufferWindow node performs automated tasks as part of the workflow.
5. **When Executed by Another Workflow** (`executeWorkflowTrigger`)
   - This executeWorkflowTrigger node performs automated tasks as part of the workflow.
6. **Facebook** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
7. **LinkedIn** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
8. **Short** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
9. **YouTube Short** (`noOp`)
   - This toolWorkflow node performs automated tasks as part of the workflow.
10. **pollinations.ai1** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
11. **Save Image to imgbb.com** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
12. **Gmail** (`gmail`)
   - This gmail node performs automated tasks as part of the workflow.
13. **Social Media Schema** (`googleDocs`)
   - This googleDocs node performs automated tasks as part of the workflow.
   - 操作: get
14. **Social Media System Prompt** (`googleDocs`)
   - This googleDocs node performs automated tasks as part of the workflow.
   - 操作: get
15. **gpt-40-mini** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
16. **Instagram Image** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
17. **X Post** (`twitter`)
   - This twitter node performs automated tasks as part of the workflow.
18. **Instragram Post** (`facebookGraphApi`)
   - This facebookGraphApi node performs automated tasks as part of the workflow.
19. **Facebook Post** (`facebookGraphApi`)
   - This facebookGraphApi node performs automated tasks as part of the workflow.
20. **LinkedIn Post** (`linkedIn`)
   - This linkedIn node performs automated tasks as part of the workflow.
21. **Gmail User for Approval** (`gmail`)
   - This gmail node performs automated tasks as part of the workflow.
   - 操作: sendAndWait
22. **Get Social Post Image** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
23. **gpt-40-mini1** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
24. **gpt-4o-mini** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
25. **Schema** (`set`)
   - This set node performs automated tasks as part of the workflow.
26. **System Prompt** (`set`)
   - This set node performs automated tasks as part of the workflow.
27. **Parse Schema** (`code`)
   - This code node performs automated tasks as part of the workflow.
28. **Parse System Prompt** (`code`)
   - This code node performs automated tasks as part of the workflow.
29. **Compose Prompt & Schema** (`set`)
   - This set node performs automated tasks as part of the workflow.
30. **Social Media Content Creator** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
31. **Merge Prompts and Schema** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
32. **Social Content** (`set`)
   - This set node performs automated tasks as part of the workflow.
33. **Save Image to Google Drive** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
34. **Merge** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
35. **Save Social Post to Google Drive** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 操作: createFromText
36. **Google Drive Image Meta** (`set`)
   - This set node performs automated tasks as part of the workflow.
37. **Social Post JSON** (`set`)
   - This set node performs automated tasks as part of the workflow.
38. **Respond with Google Drive Id** (`set`)
   - This set node performs automated tasks as part of the workflow.
39. **Telegram Success Message (Optional)** (`telegram`)
   - This telegram node performs automated tasks as part of the workflow.
40. **Social Media Publishing Router** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
41. **Prepare Email Contents** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
42. **Is Approved?** (`if`)
   - This if node performs automated tasks as part of the workflow.
43. **File Id** (`set`)
   - This set node performs automated tasks as part of the workflow.
44. **Get Social Post from Google Drive** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 操作: download
45. **Extract as JSON** (`extractFromFile`)
   - This extractFromFile node performs automated tasks as part of the workflow.
   - 操作: fromJson
46. **Merge Image and Post Contents** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
47. **Implement Threads Here** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
48. **Implement YouTube Shorts Here** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
49. **X Response** (`set`)
   - This set node performs automated tasks as part of the workflow.
50. **Instagram Response** (`set`)
   - This set node performs automated tasks as part of the workflow.
51. **Facebook Response** (`set`)
   - This set node performs automated tasks as part of the workflow.
52. **LinkedIn Response** (`set`)
   - This set node performs automated tasks as part of the workflow.
53. **🤖Social Media Router Agent** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
54. **SerpAPI** (`noOp`)
   - This toolSerpApi node performs automated tasks as part of the workflow.
55. **Prepare Social Media Email Contents** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
56. **gpt-4o** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:48.008383
- **更新时间**: 2025-09-29T07:07:48.008395
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
