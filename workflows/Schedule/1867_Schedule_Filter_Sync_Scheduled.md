# Spotify Sync Liked Songs to Playlist

## 工作流概述

Automated workflow: Spotify Sync Liked Songs to Playlist. This workflow integrates 13 different services: filter, stickyNote, gotify, scheduleTrigger, merge. It contains 40 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `1867_Schedule_Filter_Sync_Scheduled.json`
- **工作流名称**: Spotify Sync Liked Songs to Playlist
- **触发方式**: 手动触发, 定时触发
- **节点数量**: 24 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 工作流结构

- **功能节点**: 24 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 0 个连接

### 节点列表

#### 主要功能节点

1. **Start** (`manualTrigger`)
   - This manualTrigger node performs automated tasks as part of the workflow.
2. **Schedule Trigger** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
3. **Sort first added to first item** (`sort`)
   - This sort node performs automated tasks as part of the workflow.
4. **Gotify Send deleted n from x** (`gotify`)
   - This gotify node performs automated tasks as part of the workflow.
5. **Loop delete old** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
6. **Spotify delete old** (`spotify`)
   - This spotify node performs automated tasks as part of the workflow.
   - 操作: delete
   - 资源: playlist
7. **Edit set Vars** (`set`)
   - This set node performs automated tasks as part of the workflow.
8. **Edit success to del** (`set`)
   - This set node performs automated tasks as part of the workflow.
9. **Filter Playlist x** (`filter`)
   - This filter node performs automated tasks as part of the workflow.
10. **Compare Datasets** (`compareDatasets`)
   - This compareDatasets node performs automated tasks as part of the workflow.
11. **count added** (`summarize`)
   - This summarize node performs automated tasks as part of the workflow.
12. **Loop add missing** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
13. **Spotify add Missing to x** (`spotify`)
   - This spotify node performs automated tasks as part of the workflow.
   - 资源: playlist
14. **Edit snapshot to added** (`set`)
   - This set node performs automated tasks as part of the workflow.
15. **Cound deleted** (`summarize`)
   - This summarize node performs automated tasks as part of the workflow.
16. **Sort** (`sort`)
   - This sort node performs automated tasks as part of the workflow.
17. **Set pluri** (`set`)
   - This set node performs automated tasks as part of the workflow.
18. **Merge** (`merge`)
   - This merge node performs automated tasks as part of the workflow.
19. **Gotify** (`gotify`)
   - This gotify node performs automated tasks as part of the workflow.
20. **Edit set intern vars** (`set`)
   - This set node performs automated tasks as part of the workflow.
21. **END** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
22. **Spotify get Liked Songs** (`spotify`)
   - This spotify node performs automated tasks as part of the workflow.
   - 资源: library
23. **Spotify get all playlists** (`spotify`)
   - This spotify node performs automated tasks as part of the workflow.
   - 操作: getUserPlaylists
   - 资源: playlist
24. **Spotify get Tracks of X** (`spotify`)
   - This spotify node performs automated tasks as part of the workflow.
   - 操作: getTracks
   - 资源: playlist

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

- **创建时间**: 2025-09-29T07:07:52.178124
- **更新时间**: 2025-09-29T07:07:52.178135
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
