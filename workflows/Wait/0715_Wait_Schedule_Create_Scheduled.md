# Spotify Workflow

## 工作流概述

Automated workflow: Spotify Workflow. This workflow integrates 15 different services: stickyNote, youTube, wait, scheduleTrigger, set. It contains 56 nodes and follows best practices for error handling and security.

## 基本信息

- **文件名**: `0715_Wait_Schedule_Create_Scheduled.json`
- **工作流名称**: Spotify Workflow
- **触发方式**: 定时触发, 定时触发, 定时触发, 定时触发, 定时触发
- **节点数量**: 45 个功能节点
- **状态**: ACTIVE
- **分类**: automation
- **标签**: automation, n8n, production-ready, excellent, optimized

## 工作流结构

- **功能节点**: 45 个
- **错误处理**: ✅ 已配置
- **文档说明**: ✅ 包含
- **节点连接**: 2 个连接

### 节点列表

#### 主要功能节点

1. **Get playlist snapshot** (`spotify`)
   - This spotify node performs automated tasks as part of the workflow.
   - 操作: get
   - 资源: playlist
2. **Get playlist snapshot1** (`spotify`)
   - This spotify node performs automated tasks as part of the workflow.
   - 操作: get
   - 资源: playlist
3. **If different snapshot** (`if`)
   - This if node performs automated tasks as part of the workflow.
4. **Get all musics** (`supabase`)
   - This supabase node performs automated tasks as part of the workflow.
   - 操作: getAll
5. **Update to_delete to true** (`supabase`)
   - This supabase node performs automated tasks as part of the workflow.
   - 操作: update
6. **Add music** (`supabase`)
   - This supabase node performs automated tasks as part of the workflow.
7. **Compare Datasets** (`compareDatasets`)
   - This compareDatasets node performs automated tasks as part of the workflow.
8. **Spotify** (`spotify`)
   - This spotify node performs automated tasks as part of the workflow.
   - 操作: getTracks
   - 资源: playlist
9. **No Operation, do nothing** (`noOp`)
   - This noOp node performs automated tasks as part of the workflow.
10. **Get all musics not in youtube playlist** (`supabase`)
   - This supabase node performs automated tasks as part of the workflow.
   - 操作: getAll
11. **Every day at noon** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
12. **Every day at noon + 1mn** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
13. **Every hour** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
14. **Wait 1 hour** (`wait`)
   - This wait node performs automated tasks as part of the workflow.
15. **variables** (`set`)
   - This set node performs automated tasks as part of the workflow.
16. **Search video** (`youTube`)
   - This youTube node performs automated tasks as part of the workflow.
   - 资源: video
17. **Get video duration** (`youTube`)
   - This youTube node performs automated tasks as part of the workflow.
   - 操作: get
   - 资源: video
18. **Loop Over Items** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
19. **If video duration ~= music duration** (`if`)
   - This if node performs automated tasks as part of the workflow.
20. **Add music to playlist** (`youTube`)
   - This youTube node performs automated tasks as part of the workflow.
   - 资源: playlistItem
21. **Add youtube id to row** (`supabase`)
   - This supabase node performs automated tasks as part of the workflow.
   - 操作: update
22. **Discord** (`discord`)
   - This discord node performs automated tasks as part of the workflow.
23. **Discord1** (`discord`)
   - This discord node performs automated tasks as part of the workflow.
24. **Set youtube id to NOTFOUND if no matching** (`supabase`)
   - This supabase node performs automated tasks as part of the workflow.
   - 操作: update
25. **Aggregate** (`aggregate`)
   - This aggregate node performs automated tasks as part of the workflow.
26. **If no result** (`if`)
   - This if node performs automated tasks as part of the workflow.
27. **data** (`set`)
   - This set node performs automated tasks as part of the workflow.
28. **variables2** (`set`)
   - This set node performs automated tasks as part of the workflow.
29. **variables1** (`set`)
   - This set node performs automated tasks as part of the workflow.
30. **Loop Over Items1** (`splitInBatches`)
   - This splitInBatches node performs automated tasks as part of the workflow.
31. **data1** (`set`)
   - This set node performs automated tasks as part of the workflow.
32. **Get playlist items** (`youTube`)
   - This youTube node performs automated tasks as part of the workflow.
   - 操作: getAll
   - 资源: playlistItem
33. **Playlist items to be deleted** (`compareDatasets`)
   - This compareDatasets node performs automated tasks as part of the workflow.
34. **Get all musics that should be in playlist** (`supabase`)
   - This supabase node performs automated tasks as part of the workflow.
   - 操作: getAll
35. **Remove Duplicates** (`removeDuplicates`)
   - This removeDuplicates node performs automated tasks as part of the workflow.
36. **Remove video from playlist** (`youTube`)
   - This youTube node performs automated tasks as part of the workflow.
   - 操作: delete
   - 资源: playlistItem
37. **Check for deleted videos** (`compareDatasets`)
   - This compareDatasets node performs automated tasks as part of the workflow.
38. **Set youtube_video_id to null** (`supabase`)
   - This supabase node performs automated tasks as part of the workflow.
   - 操作: update
39. **Get all musics to be deleted** (`supabase`)
   - This supabase node performs automated tasks as part of the workflow.
   - 操作: getAll
40. **Delete music** (`supabase`)
   - This supabase node performs automated tasks as part of the workflow.
   - 操作: delete
41. **Every day at midnight** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.
42. **variables3** (`set`)
   - This set node performs automated tasks as part of the workflow.
43. **Reset NOTFOUND id to NULL** (`supabase`)
   - This supabase node performs automated tasks as part of the workflow.
   - 操作: update
44. **variables4** (`set`)
   - This set node performs automated tasks as part of the workflow.
45. **Every month** (`scheduleTrigger`)
   - This scheduleTrigger node performs automated tasks as part of the workflow.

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

- **创建时间**: 2025-09-29T07:07:58.775353
- **更新时间**: 2025-09-29T07:07:58.775371
- **版本**: 1.0.0
- **所有者**: n8n-user

---

*此文档由自动化工具生成，描述了 n8n 工作流的结构和用途。*
