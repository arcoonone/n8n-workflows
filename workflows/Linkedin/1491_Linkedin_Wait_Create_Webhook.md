# Hacker News to Video Template - AlexK1919

## 工作流概述

Automated workflow: Hacker News to Video Template - AlexK1919. This workflow integrates 22 different services: stickyNote, youTube, lmChatOpenAi, if, splitInBatches. It contains 82 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1491_Linkedin_Wait_Create_Webhook.json`
- **工作流名称**: Hacker News to Video Template - AlexK1919
- **触发方式**: 手动触发
- **节点数量**: 39 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Google Drive**
- **Http Request**
- **No Op**

## 工作流结构

- **功能节点**: 39 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 139 个连接

### 节点列表

#### 主要功能节点

1. **When clicking ‘Test workflow’** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
2. **Hacker News** (`hackerNews`)
   - This hackerNews node performs automated tasks as part of the workflow.
   - 资源: all
3. **Loop Over Items** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
4. **OpenAI Chat Model3** (`noOp`)
   - This lmChatOpenAi node performs automated tasks as part of the workflow.
5. **HTTP Request1** (`noOp`)
   - This toolHttpRequest node performs automated tasks as part of the workflow.
6. **Structured Output Parser** (`noOp`)
   - This outputParserStructured node performs automated tasks as part of the workflow.
7. **Upload to Minio** (`s3`)
   - This s3 node performs automated tasks as part of the workflow.
   - 操作: upload
8. **News1** (`set`)
   - This set node performs automated tasks as part of the workflow.
9. **Leo - Improve Prompt** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
10. **Leo - Get imageId** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
11. **Runway - Create Video** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
12. **Runway - Get Video** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
13. **Wait2** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
14. **If Topic** (`if`)
   - This if node performs automated tasks as part of the workflow.
15. **Get Image** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
16. **Prompt Settings1** (`set`)
   - This set node performs automated tasks as part of the workflow.
17. **Leo - Generate Image** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
18. **Wait1** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
19. **Limit** (`limit`)
   - This limit node performs automated tasks as part of the workflow.
20. **Image Analysis** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.
   - 操作: analyze
   - 资源: image
21. **Wait3** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
22. **Article Analysis** (`noOp`)
   - This agent node performs automated tasks as part of the workflow.
23. **Dropbox** (`dropbox`)
   - This dropbox node performs automated tasks as part of the workflow.
24. **Google Drive** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 操作: update
25. **Microsoft OneDrive** (`microsoftOneDrive`)
   - This microsoftOneDrive node performs automated tasks as part of the workflow.
26. **YouTube** (`youTube`)
   - This youTube node performs automated tasks as part of the workflow.
   - 操作: upload
   - 资源: video
27. **Twitter** (`twitter`)
   - This twitter node performs automated tasks as part of the workflow.
28. **Instagram** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
29. **LinkedIn** (`linkedIn`)
   - This linkedIn node performs automated tasks as part of the workflow.
30. **Leo - Improve Prompt2** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
31. **Wait4** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
32. **Wait6** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
33. **Leo - Generate Image2** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
34. **Leo - Get imageId2** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
35. **Runway - Create Video2** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
36. **Runway - Get Video2** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
37. **Cre - Generate Video1** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
38. **Cre - Get Video** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
39. **Article Prep** (`noOp`)
   - This openAi node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:48.051605
- **更新时间**: 2025-09-29T07:07:48.051647
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
