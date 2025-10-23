# If Workflow

## 工作流概述

Automated workflow: If Workflow. This workflow integrates 10 different services: filter, stickyNote, code, scheduleTrigger, splitOut. It contains 23 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0503_Splitout_Code_Create_Scheduled.json`
- **工作流名称**: If Workflow
- **触发方式**: 定时触发
- **节点数量**: 17 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 集成服务

此工作流集成了以下服务：

- **Spotify**

## 工作流结构

- **功能节点**: 17 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 0 个连接

### 节点列表

#### 主要功能节点

1. **If no playlist** (`if`)
   - This if node performs automated tasks as part of the workflow.
2. **Create Downloads Playlist** (`spotify`)
   - This spotify node performs automated tasks as part of the workflow.
   - 操作: create
   - 资源: playlist
3. **Get Liked Tracks** (`spotify`)
   - This spotify node performs automated tasks as part of the workflow.
   - 资源: library
4. **Loop Over Items** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
5. **Aggregate** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
6. **Split Out** (`splitOut`)
   - This splitOut node performs automated tasks as part of the workflow.
7. **Add tracks to Downloads** (`spotify`)
   - This spotify node performs automated tasks as part of the workflow.
   - 资源: playlist
8. **Get Downloads Playlist** (`spotify`)
   - This spotify node performs automated tasks as part of the workflow.
   - 操作: get
   - 资源: playlist
9. **Filter out new tracks** (`code`)
   - This code node performs automated tasks as part of the workflow.
10. **Get tracks to remove** (`code`)
   - This code node performs automated tasks as part of the workflow.
11. **Remove oldest tracks from Downloads** (`spotify`)
   - This spotify node performs automated tasks as part of the workflow.
   - 操作: delete
   - 资源: playlist
12. **Filter out Downloads Playlist** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
13. **Get Updated Downloads Playlist** (`spotify`)
   - This spotify node performs automated tasks as part of the workflow.
   - 操作: get
   - 资源: playlist
14. **Get all Playlists** (`spotify`)
   - This spotify node performs automated tasks as part of the workflow.
   - 操作: getUserPlaylists
   - 资源: playlist
15. **Schedule Trigger** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
16. **If no Downloads Playlist found** (`if`)
   - This if node performs automated tasks as part of the workflow.
17. **Globals** (`set`)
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

- **创建时间**: 2025-09-29T07:07:52.641955
- **更新时间**: 2025-09-29T07:07:52.641969
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
