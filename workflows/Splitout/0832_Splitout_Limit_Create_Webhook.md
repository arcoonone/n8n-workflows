# Set Workflow

## 工作流概述

Automated workflow: Set Workflow. This workflow integrates 14 different services: filter, httpRequest, formTrigger, stickyNote, code. It contains 52 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0832_Splitout_Limit_Create_Webhook.json`
- **工作流名称**: Set Workflow
- **触发方式**: 自动触发
- **节点数量**: 31 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **N8N**

## 工作流结构

- **功能节点**: 31 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 54 个连接

### 节点列表

#### 主要功能节点

1. **set credentials** (`set`)
   - This set node performs automated tasks as part of the workflow.
2. **login n8n** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
3. **get tags** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
4. **my-projects** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
5. **Split Out** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
6. **filter owned projects** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
7. **Get folders** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
8. **Split Out2** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
9. **Remove Duplicates** (`removeDuplicates`)
   - This removeDuplicates node performs automated tasks as part of the workflow.
10. **Loop Over Items** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
11. **get workflows** (`n8n`)
   - This n8n node performs automated tasks as part of the workflow.
12. **Move workflow to folder** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
13. **Normalize names** (`set`)
   - This set node performs automated tasks as part of the workflow.
14. **Limit1** (`limit`)
   - This limit node performs automated tasks as part of the workflow.
15. **Create folders** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
16. **set folder name + id** (`set`)
   - This set node performs automated tasks as part of the workflow.
17. **set folder name + id1** (`set`)
   - This set node performs automated tasks as part of the workflow.
18. **set global** (`set`)
   - This set node performs automated tasks as part of the workflow.
19. **Filter** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
20. **Edit Fields** (`set`)
   - This set node performs automated tasks as part of the workflow.
21. **On form submission** (`formTrigger`)
   - This formTrigger node performs automated tasks as part of the workflow.
22. **Code** (`code`)
   - This code node performs automated tasks as part of the workflow.
23. **If no folder** (`if`)
   - This if node performs automated tasks as part of the workflow.
24. **If folder exists** (`if`)
   - This if node performs automated tasks as part of the workflow.
25. **set name** (`set`)
   - This set node performs automated tasks as part of the workflow.
26. **end import** (`form`)
   - This form node performs automated tasks as part of the workflow.
   - 操作: completion
27. **pass all items** (`set`)
   - This set node performs automated tasks as part of the workflow.
28. **select tags to move** (`form`)
   - This form node performs automated tasks as part of the workflow.
29. **extract name from form** (`set`)
   - This set node performs automated tasks as part of the workflow.
30. **Split Out the tags** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
31. **tags to string** (`set`)
   - This set node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:53.311441
- **更新时间**: 2025-09-29T07:07:53.311456
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
