# Create Animated Stories using GPT-4o-mini, Midjourney, Kling and Creatomate API

## 工作流概述

Automated workflow: Create Animated Stories using GPT-4o-mini, Midjourney, Kling and Creatomate API. This workflow integrates 9 different services: stickyNote, httpRequest, wait, code, switch. It contains 79 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1395_Wait_Code_Create_Webhook.json`
- **工作流名称**: Create Animated Stories using GPT-4o-mini, Midjourney, Kling and Creatomate API
- **触发方式**: 手动触发
- **节点数量**: 45 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 工作流结构

- **功能节点**: 45 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 70 个连接

### 节点列表

#### 主要功能节点

1. **output1** (`set`)
   - This set node performs automated tasks as part of the workflow.
2. **output2** (`set`)
   - This set node performs automated tasks as part of the workflow.
3. **Get Prompt** (`code`)
   - This code node performs automated tasks as part of the workflow.
4. **Basic Params** (`set`)
   - This set node performs automated tasks as part of the workflow.
5. **Get Task ID of the First Image** (`set`)
   - This set node performs automated tasks as part of the workflow.
6. **Midjourney Generator of the First Image** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
7. **Wait for the First Image Generation** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
8. **Verify the first image generation status** (`if`)
   - This if node performs automated tasks as part of the workflow.
9. **Get the First Image URL** (`set`)
   - This set node performs automated tasks as part of the workflow.
10. **Midjourney Generator of the Second Image** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
11. **Midjourney Generator of the Third Image** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
12. **Get the First Image Generation Status** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
13. **Get the Second Image Generation Status** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
14. **Get the Third Image Generation Status** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
15. **Get the Second Image URL** (`set`)
   - This set node performs automated tasks as part of the workflow.
16. **Get the Third Image URL** (`set`)
   - This set node performs automated tasks as part of the workflow.
17. **Wait for the Second Image Generation** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
18. **Get Task of the First Image** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
19. **Get Task of the Second Image** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
20. **Verify the second image generation status** (`if`)
   - This if node performs automated tasks as part of the workflow.
21. **Verify the third image generation status** (`if`)
   - This if node performs automated tasks as part of the workflow.
22. **Get Task of the Third Image** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
23. **Wait for the Third Image Generation** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
24. **Get three Image URLs** (`set`)
   - This set node performs automated tasks as part of the workflow.
25. **Generate the First Video** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
26. **Generate the Second Video** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
27. **Generate the Third Video** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
28. **Final Video Combination** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
29. **Get the Third Video URL** (`set`)
   - This set node performs automated tasks as part of the workflow.
30. **Get Video Task IDs** (`set`)
   - This set node performs automated tasks as part of the workflow.
31. **Get the First Video Task** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
32. **Verify the First Video Generation** (`if`)
   - This if node performs automated tasks as part of the workflow.
33. **Verify the Second Video Generation** (`if`)
   - This if node performs automated tasks as part of the workflow.
34. **Verify the Third Video Generation** (`if`)
   - This if node performs automated tasks as part of the workflow.
35. **Wait for Video Generation for at Least 4 min** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
36. **Wait for the First Video Generation** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
37. **Wait for the Second Video Generation** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
38. **Wait for the Third Video Generation** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
39. **Get the First Video Generation** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
40. **Get the Second Video Generation** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
41. **Get the Third Video Generation** (`switch`)
   - This switch node performs automated tasks as part of the workflow.
42. **Get the Second Video Task** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
43. **Get the Third Video Task** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
44. **When clicking Test workflow** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
45. **GPT-4o-mini Generate Image Scenario Prompt** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:59.232227
- **更新时间**: 2025-09-29T07:07:59.232278
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
