# My workflow

## 工作流概述

Automated workflow: My workflow. This workflow integrates 15 different services: convertToFile, stickyNote, httpRequest, code, scheduleTrigger. It contains 36 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1875_Code_Schedule_Automate_Scheduled.json`
- **工作流名称**: My workflow
- **触发方式**: 定时触发
- **节点数量**: 28 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 工作流结构

- **功能节点**: 28 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 21 个连接

### 节点列表

#### 主要功能节点

1. **Split Topics into Items** (`code`)
   - This code node performs automated tasks as part of the workflow.
2. **Search Posts** (`reddit`)
   - This reddit node performs automated tasks as part of the workflow.
   - 操作: search
3. **Upvotes Requirement Filtering** (`if`)
   - This if node performs automated tasks as part of the workflow.
4. **Set Reddit Posts** (`set`)
   - This set node performs automated tasks as part of the workflow.
5. **Remove Duplicates** (`code`)
   - This code node performs automated tasks as part of the workflow.
6. **Loop Over Items** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
7. **Get Comments** (`reddit`)
   - This reddit node performs automated tasks as part of the workflow.
   - 操作: getAll
   - 资源: postComment
8. **Extract Top Comments** (`code`)
   - This code node performs automated tasks as part of the workflow.
9. **Format Comments** (`code`)
   - This code node performs automated tasks as part of the workflow.
10. **Set for Loop** (`set`)
   - This set node performs automated tasks as part of the workflow.
11. **Get News Content** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
12. **Set Final Report** (`set`)
   - This set node performs automated tasks as part of the workflow.
13. **Convert to File** (`convertToFile`)
   - This convertToFile node performs automated tasks as part of the workflow.
   - 操作: toText
14. **Compress files** (`compression`)
   - This compression node performs automated tasks as part of the workflow.
   - 操作: compress
15. **Merge Binary Files** (`code`)
   - This code node performs automated tasks as part of the workflow.
16. **Google Drive6** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
17. **Google Drive7** (`googleDrive`)
   - This googleDrive node performs automated tasks as part of the workflow.
   - 操作: share
18. **Send files to Mattermost3** (`httpRequest`)
   - This httpRequest node performs automated tasks as part of the workflow.
19. **Aggregate** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
20. **Schedule Trigger** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
21. **Anthropic Chat Model** (`noOp`)
   - This lmChatAnthropic node performs automated tasks as part of the workflow.
22. **Anthropic Chat Model1** (`noOp`)
   - This lmChatAnthropic node performs automated tasks as part of the workflow.
23. **Keep Last** (`code`)
   - This code node performs automated tasks as part of the workflow.
24. **Anthropic Chat Model2** (`noOp`)
   - This lmChatAnthropic node performs automated tasks as part of the workflow.
25. **Comments Analysis** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.
26. **News Analysis** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.
27. **Stories Report** (`noOp`)
   - This chainLlm node performs automated tasks as part of the workflow.
28. **Set Data** (`set`)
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

- **创建时间**: 2025-09-29T07:07:43.815399
- **更新时间**: 2025-09-29T07:07:43.815467
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
