# Code Workflow

## 工作流概述

Automated workflow: Code Workflow. This workflow integrates 10 different services: stickyNote, filter, code, scheduleTrigger, merge. It contains 30 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0034_Code_Filter_Create_Scheduled.json`
- **工作流名称**: Code Workflow
- **触发方式**: 定时触发
- **节点数量**: 27 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Noco Db**
- **Spotify**

## 工作流结构

- **功能节点**: 27 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 0 个连接

### 节点列表

#### 主要功能节点

1. **Get current date** (`code`)
   - This code node performs automated tasks as part of the workflow.
2. **Get last 10 liked tracks** (`spotify`)
   - This spotify node performs automated tasks as part of the workflow.
   - 资源: library
3. **Check if track is saved** (`nocoDb`)
   - This nocoDb node performs automated tasks as part of the workflow.
   - 操作: getAll
4. **Is not saved** (`if`)
   - This if node performs automated tasks as part of the workflow.
5. **Create song entry** (`nocoDb`)
   - This nocoDb node performs automated tasks as part of the workflow.
   - 操作: create
6. **Get all user playlist** (`spotify`)
   - This spotify node performs automated tasks as part of the workflow.
   - 操作: getUserPlaylists
   - 资源: playlist
7. **Get monthly playlist** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
8. **Get playlist in DB** (`nocoDb`)
   - This nocoDb node performs automated tasks as part of the workflow.
   - 操作: getAll
9. **Monthly playlist exist in Spotify ?** (`if`)
   - This if node performs automated tasks as part of the workflow.
10. **Playlist exist  in DB ?** (`if`)
   - This if node performs automated tasks as part of the workflow.
11. **Create playlist in Spotify** (`spotify`)
   - This spotify node performs automated tasks as part of the workflow.
   - 操作: create
   - 资源: playlist
12. **Create playlist in DB1** (`nocoDb`)
   - This nocoDb node performs automated tasks as part of the workflow.
   - 操作: create
13. **Create playlist in DB** (`nocoDb`)
   - This nocoDb node performs automated tasks as part of the workflow.
   - 操作: create
14. **Merge** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
15. **Clean op** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
16. **Clean op2** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
17. **Get this month playlist in DB** (`nocoDb`)
   - This nocoDb node performs automated tasks as part of the workflow.
   - 操作: getAll
18. **Get this month tracks in DB** (`nocoDb`)
   - This nocoDb node performs automated tasks as part of the workflow.
   - 操作: getAll
19. **Add song to the playlist** (`spotify`)
   - This spotify node performs automated tasks as part of the workflow.
   - 资源: playlist
20. **For each tracks in liked song** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
21. **For each monthly tracks in DB** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
22. **Get this month tracks in Spotify** (`spotify`)
   - This spotify node performs automated tasks as part of the workflow.
   - 操作: getTracks
   - 资源: playlist
23. **Filter1** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
24. **Song is not present in the playlist ?** (`if`)
   - This if node performs automated tasks as part of the workflow.
25. **Clean op1** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
26. **Schedule Trigger** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
27. **End** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:42.314218
- **更新时间**: 2025-09-29T07:07:42.314236
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
