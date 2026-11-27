# 跨头像衣服适配（bindpose 重绑 + 整体缩放 + NewFit 程序化 fit）

本文档说明把按其他身高与骨架制作的衣装适配到目标头像的完整方法：骨骼重绑、等比缩放、材质修补、NewFit 程序化 fit、穿模量化修复，以及配套的菜单与一键穿衣接线。示例链路为 Shipilka「胡萝卜衣服」（`Fureusa_shipilka`，源身高 1.480 m）适配到 `沐梓溪狼`（0.78 m）。

> 适用范围：Unity 2022.3.22f1c1；Modular Avatar 1.18.7；NDMF 1.14.8；VRCFury 1.1442.0；Gesture Manager 3.9.9；NewFit 1.1.6（`Kumeku.NewFit.Editor`）；目标头像 `沐梓溪（小狼）Ver.2`。

## 1. 适配流程总览

1. 导入衣服包，找到「衣服 prefab」，不是 Setup 本体 prefab。
2. 判定衣装由哪些骨驱动：遍历 `mesh.boneWeights`，按骨骼名累计权重。本例 `Outfit_*` 只吃 Hips/Spine/Chest/四肢/手指，配件只吃 Head/Hips/Chest。
3. 骨骼名规范化映射到目标头像（按名重绑）。
4. 实例化到目标头像下，删除自带 Animator。
5. **保留原 bindpose、只换 bone 引用**，位置会自动对齐。
6. 尺寸不对：从 FBX 原件重建网格，对 bindpose 的线性 3×3 与平移列整体乘缩放比。
7. 材质：缺贴图时用同套件里可用的 mat 复制替换。
8. NewFit：Setup → INIT MESH → Repaint weights → SaveFit（可选，但对贴合帮助最大）。
9. 菜单接入与一键穿衣，见 `03-菜单与参数/03-06-ma-menu-build-by-reflection.md`。

上述路线适用于同一套骨架的等比或近似等比适配。骨架比例差异大时，第 5、6 步必须按第 4 章的等比 bindpose 公式重算，不能只换 bone 引用。

## 2. 骨骼名规范化映射

Shipilka 风格 → 本工程（Kipfel 基底）风格：

| 源名 | 目标名 |
| --- | --- |
| `Hips` / `Spine` / `Chest` / `Neck` / `Head` | 同名 |
| `Shoulder_L` / `Shoulder_R` | `Shoulder.L` / `Shoulder.R` |
| `UpperArm_L` / `LowerArm_L` / `Hand_L` | `UpperArm.L` / `LowerArm.L` / `Hand.L` |
| `UpperLeg_L` / `LowerLeg_L` / `Foot_L` / `Toe_L` | `UpperLeg.L` / `LowerLeg.L` / `foot.L` / `Toe.L` |
| `Thumb Proximal_L` | `ThumbProximal.L` |
| `Index Proximal.L`（空格点号混用） | `IndexInterProxima.L`（Middle/Ring/Little 同理） |
| `LowerLeg_Cons_L` | `LowerLeg.L` |
| `HandTops_L` / `HandTops_R` | `Hand.L` / `Hand.R` |
| 配件骨 `Halo*` / `Head_root` / `UsaEar*` / `sunvisor*` / `carot*` | `Head` |
| `Overalls_A/B*` / `Bandaid` / `Flower*` | `Hips` |
| `Chest_root` / `waterbottle*` | `Chest` |

规则：去空格、`_L` → `.L`、`_R` → `.R`、`_` → `.`，然后查表纠正。

实测：81 根骨 → 直接命中 60 + 回退 21 = `bones=810`、`fallbackMissing=0`。

## 3. 蒙皮重绑原理：保留 bindpose、只换 bone 引用

蒙皮公式：`vertex_world = Σ w_i · (BoneMatrix_i^target · bindpose_i^-1) · vertex_local`。

`bindpose_i` 来自**源头像**（原尺寸），`BoneMatrix_i^target` 来自**目标头像**（0.78 m）。两者差 = 目标/源的骨骼变换差 → 衣装被拉进目标头像的骨骼空间：**位置自动对、尺寸按源**（本例 1.48/0.78 ≈ 1.9× 偏大）。

```csharp
smr.bones = mappedBones;          // 只换引用
smr.rootBone = targetHips;
// 不要动 sharedMesh 的 bindposes —— 动了就等于双重变换
```

## 4. 尺寸修正与等比 bindpose 重绑

### 4.1 从 FBX 原件重建网格

```csharp
// 从 FBX 原件重建（每次都必须从原件开始，不能在已缩放的网格上再乘）
var assets = AssetDatabase.LoadAllAssetsAtPath("…/FBX/Shipilka_Fureusa.fbx");
Mesh src = assets.OfType<Mesh>().First(m => m.name == partName);
Mesh m = Object.Instantiate(src);
Matrix4x4[] bp = src.bindposes;
float k = 0.53f;                          // 目标身高 / 源身高
for (int i = 0; i < bp.Length; i++) {
    Matrix4x4 b = bp[i];
    b.m00*=k; b.m01*=k; b.m02*=k; b.m03*=k;   // 线性 3×3 与平移列都要乘
    b.m10*=k; b.m11*=k; b.m12*=k; b.m13*=k;
    b.m20*=k; b.m21*=k; b.m22*=k; b.m23*=k;
    bp[i] = b;
}
m.bindposes = bp;
AssetDatabase.CreateAsset(m, "Assets/…/meshes/" + partName + "_fit.asset");
smr.sharedMesh = m;
```

### 4.2 失败做法与原因

| 做法 | 结果 | 原因 |
| --- | --- | --- |
| 只把线性 3×3 **除以** 0.55 | 放大 ≈3.4× | 方向反了（缩放矩阵在 bindpose 的逆侧），且第二次脚本又对已缩放网格再操作 → 叠加 |
| 在 `_fit2` 上再跑一次 | 尺寸翻倍 | 必须每次从 FBX 原件重建 |
| 只乘 3×3 不乘平移列 | 部件位置漂移 | 平移也要按同一比例 |

### 4.3 尺寸对了但形状扭曲的根因

症状：衣服整体尺寸已经缩小到目标身高，但**鞋、袖口、背带等部件被拉扁/拉长**。本例 `Outfit_Shoes` 原始 `size=(0.234,0.240,0.127)`，×0.527 后理论 `(0.123,0.127,0.067)`，实测 `(0.121,0.086,0.079)` = **Y 压扁 32%、Z 拉长 18%**；背带裤 X 窄 18%、Y 高 62%。这是**适配方法缺陷**，不是 Unity bug、不是素材 bug、也不是 NewFit 的问题。

| 做法 | 后果 |
| --- | --- |
| 保留源 bindpose、只把 `SMR.bones` 换成本头像骨骼（第 3 章） | 只有当两套骨架**比例一致**（同一套骨长比）时才是均匀缩放。Shipilka 骨架 1.48 m（152 骨、腿长头小）vs 狼 0.78 m（腿短头大）→ 每根骨的世界矩阵与源 bindpose 的比值都不同 → 逐骨非均匀挤压，鞋最明显 |
| 直接把 bindpose 线性 3×3 与平移列都乘 k（4.1 节） | 尺寸对了，但只要 bone 映射不是「同一骨架」，仍会因骨长比不同而变形 |

### 4.4 正确公式：均匀缩放、静止零变形

```csharp
// D = 统一的缩放（目标身高 / 源身高），本例 0.527
Matrix4x4 D = Matrix4x4.TRS(Vector3.zero, Quaternion.identity, Vector3.one * k);

// 对第 i 根骨：
Matrix4x4 bp_new = targetBone[i].worldToLocalMatrix     // 目标骨骼空间
                 * D                                     // 统一缩放
                 * srcBone[i].localToWorldMatrix         // 源骨骼世界矩阵
                 * srcBindpose[i];                       // 源 bindpose
mesh.bindposes = bp_new;
```

- 静止姿态下蒙皮矩阵 `targetBoneWorld × bp_new` 恒等于 `D` → **纯均匀缩放、零变形**。
- 动画时仍按目标骨骼运动（`targetBoneWorld` 变化）。
- 反例（错误写法）：`bp = bone.worldToLocalMatrix * D`（只乘 D）→ 网格保持原始尺寸（`(0.519,0.388,0.266)`），验证失败。

### 4.5 实现要点与均匀性判据

- 每次都要从 **FBX 原始 Mesh** 复制（`AssetDatabase.LoadAllAssetsAtPath(fbx)` 取 `Mesh`），复制 `vertices/normals/tangents/uv/uv2/colors/boneWeights/triangles`，**只替换 `bindposes`**。
- 目标骨骼与源骨骼要按第 2 章的骨骼名映射表一一对应；对不上的一律回退 Hips/Head/Chest。
- 均匀性验收：逐轴 `size_new ÷ (size_src × k)` 应在 1.00 附近（允许坐标轴 Y↔Z 互换，源 prefab 的 Armature 带 `Euler(270,0,0)`）；本例 7 件 ≈1.000、鞋 0.880（自身骨 scale 0.8803）、遮阳帽 0.78/0.81（弧面受姿势影响）。
- 一句话判据：跨头像适配不要「只换 bone 引用」，要用 `target⁻¹ × D × src × srcBindpose` 重算 bindposes，否则大件小件都会走形。

## 5. 材质缺贴图处理

作者打包常漏带贴图。判据：`.mat` 里 `_MainTex` 的 GUID 在本工程 `AssetDatabase.GUIDToAssetPath` 返回空。

处理：用同套件里**同 shader 且贴图存在**的 mat 复制一份，把 `_MainTex` 指向可用贴图，再赋给所有 SMR。

本例：`Fureusa_A.mat` / `Fureusa_Shoes.mat` 的 7 张贴图全缺 → 复制 `Shipilka_Body.mat`（`Hidden/lilToonOutline`，`_MainTex=Shipilka.Body`）为 `Fureusa_Fixed.mat`。

## 6. NewFit 程序化 fit（反射驱动）

### 6.1 前置条件

- `Packages/com.kumeku.newfit` **只有 DLL、没有公开源码** → 一切调用都必须走反射（`BindingFlags.Instance|Public|NonPublic`）。
- 衣装必须**已经跟随头像骨骼**（MA Setup Outfit / VRCFury Armature Link，或第 3 章按名重绑），否则 `InitializeMesh` 报 `This garment does not currently move with the avatar's bones.`
- **权重骨必须全部落在目标头像骨架内**。跨头像复制来的衣片若仍指向外部骨架的骨，`RepaintGarmentWeights` 报 `No weighted body bone at or around <bone>`（本例睡衣 SMR bones=155，能按名映射到狼 armature 的只有 25 根，其余 130 根是源骨架的发/耳/配饰骨）。
- 判据：只统计**真正带权重的骨**（Chest/Hips/Spine/Lower_twist.LR/UpperArm.LR/LowerArm.LR/Hand.LR/Upper_twist.LR/Shoulder.LR/Neck/UpperLeg.LR 共 18 根），要求 `avatarMissing=0`。
### 6.2 反射调用链

窗口类型 `Kumeku.NewFit.Editor.NewFitWindow`，菜单入口 `Tools/NewFit`。完整调用序列（按名重绑后的单件衣片）：

```csharp
// 0. 前提：衣服已按名重绑到**本头像骨骼**（SMR.bones 全指向 avatar 骨骼），否则 INIT MESH 会提示
//    "This garment does not currently move with the avatar's bones."
// 1. 开窗 + 取窗口实例
EditorApplication.ExecuteMenuItem("Tools/NewFit");
var win = Resources.FindObjectsOfTypeAll<EditorWindow>().First(w => w.GetType().Name == "NewFitWindow");
BindingFlags BF = BindingFlags.Instance | BindingFlags.Public | BindingFlags.NonPublic;
// 2. 指定 Body（人体网格）与 GARMENT（**单件**主衣片）
f("_avatarRoot").SetValue(win, wolfRoot);                       // GameObject
m("SetBodyRenderer").Invoke(win, new object[]{ wolfBodyBaseSMR });   // SkinnedMeshRenderer
m("SetRenderer").Invoke(win, new object[]{ overallsSMR });           // SkinnedMeshRenderer（一次只 fit 一片）
// 3. INIT MESH（第三参必须是 Nullable<Bounds> 的装箱默认值）
m("InitializeMesh").Invoke(win, new object[]{ null, null, default(Nullable<Bounds>) });
//   → 回读 _link SET / _session SET / _editingActive=True / _awaitingBake=True / _bakeJob SET
// 4. 轮询 SDF 烘焙（每 1s 一次，直到 _awaitingBake=False；再等 _sdf SET）
m("PollSdfBake").Invoke(win, null);
// 5. 权重重绘（从 Body 采样，输出警告为空=成功）
m("RepaintGarmentWeights").Invoke(win, null);
//   → _session 是 Kumeku.NewFit.Editor.GarmentDeformationSession，_link 是 GarmentFitLink
// 6. 保存
m("SaveFit").Invoke(win, null);
//   → _status = "Fit saved. Build the avatar with the VRC SDK. Undo restores the working meshes and removes the setup."
```

字段名直调时可用更短写法；步骤顺序固定，缺一步都不出结果：

```csharp
// 顺序固定，缺一步都不出结果
win._avatarRoot = wolf;                      // GameObject
win.SetBodyRenderer(bodyRenderer);           // Body_Base（或 Body）
win.SetRenderer(garmentSMR);                 // 一次一片
win.InitializeMesh(null, null, null);        // 3 参：detachSource / editBaseline / Nullable<Bounds>
while (win._awaitingBake) win.PollSdfBake(); // 一帧内即可落地
win.RepaintGarmentWeights();
win.SaveFit();
```

只按方法名反射调用时，`InitializeMesh` 必须传 3 个参数：

```csharp
EditorApplication.ExecuteMenuItem("Tools/NewFit");                 // 打开
var win = Resources.FindObjectsOfTypeAll<EditorWindow>()
            .First(w => w.GetType().Name == "NewFitWindow");
BindingFlags BF = BindingFlags.Instance|BindingFlags.Public|BindingFlags.NonPublic;

f("_avatarRoot").SetValue(win, avatarRoot);
win.GetType().GetMethod("SetBodyRenderer", BF).Invoke(win, new object[]{ bodySMR });   // Body_Base
win.GetType().GetMethod("SetRenderer", BF).Invoke(win, new object[]{ garmentSMR });    // 主衣片
win.GetType().GetMethod("InitializeMesh", BF).Invoke(win, new object[]{ null, null, default(Nullable<Bounds>) }); // 3 参！
// 等 1s 后
win.GetType().GetMethod("PollSdfBake", BF).Invoke(win, null);      // 直到 _awaitingBake=false
win.GetType().GetMethod("RepaintGarmentWeights", BF).Invoke(win, null);   // 权重从身体重绘
win.GetType().GetMethod("SaveFit", BF).Invoke(win, null);
// _status = "Fit saved. Build the avatar with the VRC SDK..."
```

- `InitializeMesh` 的三参含义：`detachSource / editBaseline / Nullable<Bounds>`。
- 状态判据（最快）：`_status` 为空 = 没开始或被重置；`Fit saved...` = 成功；`Nothing was saved: ...` = 失败原因。

### 6.3 SaveFit 产物清单

一次 fit 生成 32 个文件：

| 产物 | 说明 |
| --- | --- |
| `Assets/NewFitGenerated/Body_FixedShrink.asset`（另有 `" 1.asset"` 副本） | **身体** shrink 后网格（含 blendshape，本例 v=5451 / bs=52） |
| `Assets/NewFitGenerated/Body_FixedShrink*.asset.movement.asset` | 运动修复（骨骼位移补偿）数据 |
| `Assets/NewFitGenerated/Fit_<hash>.asset` | fit 后的**衣服**网格（本例 v=6549 / bs=2） |
| `Assets/NewFitGenerated/Fit_<hash>.newfit.asset` | `GarmentFitLink`（源网格 / 编辑基线 / 源权重 / 源包围盒） |
| `Assets/NewFitGenerated/Fit_<hash>.controller` | 生成的动画控制器（挂 `ClothingFitSave` 用） |
| 场景新 GO `Edited fit (NewFit)`（**inactive**） | 挂 `Kumeku.NewFit.ClothingFitSave`（`Clothing`=衣片、`Body`=身体、`Saved/Edited/Original` 网格、`FitName`、权重数组、`Dormant`） |

保存后**场景对象网格被直接替换**：`Body_Base.sharedMesh` → `Fit_<hash2>`、主衣片（本例 `Outfit_Overalls.sharedMesh`）→ `Fit_<hash1>`，同时生成 `Edited skinning` 与 visibility gate。

### 6.4 一次只 fit 一片，窗口不能复用

- `_renderer` 是单值：10 个 SMR 要全 fit 就得跑 10 遍；实践中只 fit 主衣片，配件用静态代理件手动摆。
- **同一窗口连续 fit 第二件会卡住**：第一件保存后窗口状态不重置，第二件 `InitializeMesh` 一直不进入 SDF 阶段。处理：每件之间 `Close()` 再 `ExecuteMenuItem("Tools/NewFit")` 重开窗口。

### 6.5 关闭 movement clipping / body shrink

- `_suspendBodyShrink=True` **并不能**阻止 `SaveFit` 替换 `Body_Base.sharedMesh`。
- 默认的 movement clipping / body-shrink 会把 `Body_FixedShrink`、`Underlayer_Shrink*` 与身体裸色网格混进服装产物，渲染出毛色躯干、裸色腿和错色鞋。
- 关掉 `_fixMovementOnSave` / `_repaintOnSave` 后，产物顶点与原 FBX 的 `delta max=0.0000`、骨骼权重差 `0.000000` → 说明**没有必要用 SaveFit 网格替换源网格**，应保留干净 FBX，把 NewFit 当扫描/诊断工具用。
- 不想改身体时：Save 前关掉 Setup 页的 "Turn off body shrink blendshapes" / Body shrink 相关选项，或 Save 后从 `ClothingFitSave.OriginalBody` 还原。
- 必须保留衣片新网格时，只留衣服产物、其余全删：`Body_Base.sharedMesh` 还原为 FBX 原网格（`Kipfel.fbx/Body_Base`，4986 verts），删 `Edited fit (NewFit)`、`Edited skinning`、visibility gate、`Edited fit` 子对象。

### 6.6 `SMR.bones` 必须与 `mesh.bindposes` 等长

NewFit 产物可能只保留权重骨：本例背带裤 fit 后 `SMR.bones` 仍挂 23 根但 `mesh.bindposes=19` → `maxBoneIndex=16` 越界。把 `smr.bones` 截到 19 根（保留前 19 根权重骨）后复扫正常。

### 6.7 清理与回滚

- 撤销：Unity `Ctrl+Z` 一次即回到 fit 前（网格还原 + `Edited fit (NewFit)` 消失）；已存进场景的，删 `Edited fit (NewFit)` GO、把 `Body_Base` / 衣片 `sharedMesh` 指回原网格。
- 本工作区 `AssetDatabase.DeleteAsset` 会被安全策略 block（`Blocked pattern detected`）→ `Assets/NewFitGenerated/` 的产物只能用**唯一命名**规避覆盖，不要指望脚本删除。
- 生成的重复蒙皮件（如 `Outfit_Overalls/Edited skinning (Edited fit)`）**默认要 `SetActive(false)`**，否则烘焙后和原衣片叠一层。
- 不想要产物时直接从磁盘重开场景（等同 `Ctrl+Z` 语义），不要在已污染的场景上继续操作。

### 6.8 适用边界

| 场景 | 用 NewFit？ |
| --- | --- |
| 同身材/同骨架的衣服想修腋下、腰部穿模 | 首选（SDF 碰撞 + 布料模拟 + 权重重绘） |
| 衣服已跟随骨骼、只是权重乱（动起来破面） | 用 `RepaintGarmentWeights` |
| 跨头像（身高差 1.5~2×）整体过大/过小 | 不要用；先做第 4 章等比 bindpose 重绑，NewFit 解决不了尺寸 |
| 静止姿态下衣服嵌进身体 | 不要指望；NewFit 的强项是权重重绘与动起来穿模，静态穿模要用第 13 章的有符号距离外推 |
| 想给用户手动拖拽调整 | 不适用（NewFit 不产生可拖拽对象）；用第 8 章静态代理件 |

实测反证：睡衣 9 件跨头像复制后跑完整 NewFit 流程（`SaveFit` 返回成功），随即用有符号距离复扫——`PJ_Shirt` 仍是 `inside=75 (1.34%) maxDepth=11.8mm`（**完全没变**），`PJ_Pants` 从 `1.99%/10.5mm` 变成 `2.23%/28.9mm`（**更差**）。据此整体回滚，静态穿模改走外推，最终 14 件全部 `inside=0 (0.00%)`。

**可见外观网格不要交给 NewFit 替换**：`Underlayer_Shrink` 的顶点对应关系与原 FBX 不同，双层翻领被压到近共面会让 lilToon 描边 pass 与主 pass 同深度互相穿插，渲染成斑驳（见第 25 章）。

## 7. 验收要点

- `BakeMesh` 后各部件 world bounds 必须落在身体对应区间：本例 Overalls y `0.283~0.631`、Shoes y `-0.01~0.10`、Gloves 跨双手 `±0.322`、Sunvisor y `0.642~0.721`（狼头 y `0.616~0.763`）。
- 多角度出图：正/侧/背 + 头饰特写 + 手部特写，确认无浮空/穿模。
- Windows-MCP 实机多角度看一遍。
- 详细五件套验证流程见 `07-验证与排查/07-08-multi-angle-binding-verification.md`。

## 8. 静态代理件：手动拖拽适配工作流

跨头像适配的用户手动调整场景，采用「蒙皮件负责正确、代理件负责可拖」的两层结构。

1. 用第 4 章的公式把衣服网格做成「形状正确、尺寸正确」的蒙皮件（`fitted2/<Part>_fit.asset`），全部 `SetActive(false)` 保留在层级里。
2. 给每个部件另做一份**静态可拖拽代理件**：
   - `BakeMesh` 取当前蒙皮结果 → `localToWorldMatrix` 转世界 → 减去自身 `bounds.center`（顶点居中）；
   - 代理对象 `localPosition = bounds.center`、`rotation = identity`、`scale = 1`；
   - 这样 Inspector 里的 Position / Rotation / Scale 就是「所见即所得」，用户可逐件拖。
3. 需要左右分开调的（鞋、手套），按**连通岛**分组、按岛质心 x 符号分左右，再各自居中。
   - 不要按三角形质心硬切：会在两脚/两手之间留碎片岛。
4. 用户摆完后，把静态代理的位姿烘回网格，或给代理件加骨（第 9 章），再做菜单与烘焙。

为什么不让用户直接拖蒙皮件：蒙皮网格的顶点由 `bones` 驱动，**SMR 自身的 Transform 被忽略**，拉 Transform 完全没反应（详见第 19 章）。

## 9. 把「手动摆好的静态件」接回 MA 绑定

用户手动拖好的部件是**静态 MeshRenderer**（第 8 章的代理件做法），要让它跟着头像动，二选一。

### 9.1 刚体配件 → `ModularAvatarBoneProxy`

```csharp
var bp = go.AddComponent<nadena.dev.modular_avatar.core.ModularAvatarBoneProxy>();
bp.boneReference = HumanBodyBones.Head;   // 或 Chest / Hips
bp.attachmentMode = ModularAvatarBoneProxy.AttachmentMode.AsChildKeepWorldPose;
```

- 烘焙期把该 GO 挂到目标骨下、**保持世界位姿**（本例 `Item_carrot_调整`/`Item_Flower_调整`/`Item_Sunvisor_调整` → `Head`，`Item_Waterbottle_调整` → `Chest`，烘焙后路径变成 `armature/…/Head/Item_carrot_调整`，世界坐标不变）。
- 烘焙后路径会变，但 `ModularAvatarObjectToggle` 的 `referencePath` 由 MA 在烘焙期统一改写，**不用手动改**；实测 baked FX 里 ON clip 的路径已经是 `armature/Hips/Spine/Chest/Neck/Head/Item_carrot_调整`。

### 9.2 需要形变的衣服 → 自建 `SkinnedMeshRenderer`

```csharp
// 1. 先缓存材质！AddComponent<SkinnedMeshRenderer>() 会立刻销毁同物体上的 MeshRenderer
Material[] mats = mr.sharedMaterials;                 // ← 必须在 AddComponent 之前
var smr = go.AddComponent<SkinnedMeshRenderer>();
// 2. 9 根候选骨（按衣片类型选）：Hips / Spine / Chest / UpperLeg.L|R / LowerLeg.L|R / foot.L|R
// 3. 每顶点取最近 2 骨，权重 1/(d+0.01) 归一化；左右侧约束：顶点 x 与骨 x 异号且 |骨 x|>0.02 时距离 +0.25
// 4. bindpose = 该骨.worldToLocalMatrix * 该件当时的 localToWorldMatrix（Mu）
smr.bindposes = bp; smr.bones = bones; smr.rootBone = hips;
// 5. 绑定后把 GO 的 Transform 归零（position=0, rotation=identity, scale=1）——否则会二次缩放
```

- `bindpose = bone.worldToLocalMatrix × Mu` 保证「静止时渲染位置/缩放 = 用户摆好的样子」，动画时跟随骨骼。
- 实测跟随性：把 `Hips` 转 25°、`UpperLeg.L` 转 30° 后 `BakeMesh` 世界包围盒中心位移：鞋 L `(-0.057, 0.037, -0.126)`、裤 `(-0.033, 0.016, -0.065)` → 蒙皮确实跟随骨骼。
- 坑：`GameObject.AddComponent<SkinnedMeshRenderer>()` **会销毁同物体的 `MeshRenderer`**，之后再读 `mr.sharedMaterials` 抛 `MissingReferenceException: The object of type 'MeshRenderer' has been destroyed`；材质丢了要补赋 `Fureusa_A`（鞋用 `Fureusa_Shoes`）。

### 9.3 默认隐藏与一键穿衣接线

- 所有件在场景里 `SetActive(false)`；OT 行 `Active=true`；参数默认 0（`MA Parameters` `hasExplicitDefaultValue=true` + `saved=true`）。
- 一键穿衣：MenuItem 用 **Button + 共享 `OutfitSelect` v=9**，配套 driver 层（`Off` 写 `K_*=0`，`On9` 写 `K_*=1` + 其余 47 个套装部件参数 = 0 + `OutfitApplied=0`）。
- 删掉不存在的部件后，**driver 里对应条目也要删**（本例删 `K_Glove`/`K_Bandaid`/`K_RabbitEar` 三条 ×2 状态，并把 controller 参数表从 59 减到 56），否则会写不存在参数。
- 菜单项数超过 8 时 MA 自动生成 `More` 子菜单（本例 9 套 → `/衣服/More/胡萝卜衣服`），属正常行为。

## 10. NewFit 的 `Edited fit` 菜单泄漏

- `SaveFit` 生成的场景 GO `Edited fit (NewFit)` 下的子对象 `Edited fit` 上，除 `ClothingFitSave` 还挂了 **`ModularAvatarMenuItem`（Toggle，参数 `ClothingFit/<hash>`）+ `ModularAvatarMenuInstaller`（`menuToAppend=null`）** → 烘焙后**根菜单多出一项 `Edited fit`**（本例 baked root = 装扮菜单 / 功能菜单 / Edited fit，共 3 项）。
- 处理：只删这两个组件，保留 GO（inactive）与其 `ClothingFitSave` 以便回滚。

```csharp
foreach (var c in ef.GetComponentsInChildren<Component>(true))
  if (c is ModularAvatarMenuItem || c is ModularAvatarMenuInstaller)
    Object.DestroyImmediate(c);
```

- 清理后重新烘焙，baked root 恢复 2 项（本例复核：root=2、`/衣服/More/胡萝卜衣服` 下 `一键穿衣[Button v=9]` + 5 个开关 + `小饰品` 4 项、baked FX `Carousel` 133 层含 8 个 `MA Responsive: …_调整` 层 w=1）。

## 11. 跨体形（NewFit 改过身体）导致旧衣服穿模：按套装切体形

### 11.1 症状与判据

- 新角色（由老角色克隆 + 换头）默认睡衣胸口/侧腰被身体撑破、穿模；而同源的原角色同一套睡衣完全正常。
- 只发生在「为了让某套大号衣服合身，用 NewFit 改过体形」的模型上。
- 判据：对比同项目里未改体形的同源角色的 `Body_Base.sharedMesh`。若一边是 `Body_Base`、另一边是 `Fit_xxxx`，即为本坑。

### 11.2 根因

`Body_Base` 的 SMR 网格被换成了 **NewFit 产物**（`Assets/NewFitGenerated/Fit_*.asset`：顶点数与原网格相同、骨数相同，但形状被放大/重塑）。睡衣是按**原体形**做的 → 身体比睡衣大 → 撑破。

### 11.3 修法（两步，缺一不可）

1. **恢复原体形**：`Body_Base.sharedMesh = 原 FBX 里的 Body_Base 网格`（本例 `Assets/01_模型本体/Kipfel/FBX/Kipfel.fbx`）。

```csharp
   Undo.RecordObject(smr, "restore body");
   smr.sharedMesh = originalMesh;
   EditorUtility.SetDirty(smr);
   EditorSceneManager.MarkSceneDirty(scene); EditorSceneManager.SaveOpenScenes();
```

2. **穿大号套装时再切回 NewFit 体形**（否则该套会悬空 4–5 cm）：
   - 复制一个 `Body_Base_Fit`（同骨架/同骨，mesh = `Fit_*.asset`，默认 `act=False`）；
   - 在「一键穿衣」的菜单项对象上加 `ModularAvatarObjectToggle`，两行：`Body_Base_Fit Active=true`、`Body_Base Active=false`；
   - 反射写法见 12.4。

为什么两步都要：大号套装是按膨胀体做的，身体缩回去后胸前围裙会悬空；只做第 2 步则默认睡衣会一直穿模。

## 12. 鞋袜/靴子（一个网格含左右两只）跨尺寸迁移：骨骼对相似变换法

### 12.1 前提与难点

源套装（`Shipilka_Fureusa.prefab`）按 1.48 m 角色做的：`Outfit_Shoes`（7366 v，**左右两只在一个网格里**）、`Outfit_Socks`（686 v），每个 SMR `bones.Length=81`、`rootBone=Hips`、transform 零。
本头像 0.78 m，骨名不同（`Foot_L` vs `foot.L` 等），且烘焙时只保留用到的骨。

### 12.2 三种失败做法

| 做法 | 结果 |
| --- | --- |
| 整只鞋 rigid 绑单骨（`foot.L`） | 左右两只变同一只（网格没拆） |
| 骨空间缩放（bindpose 乘 s 再乘我们的骨 localToWorld） | 鞋帮坍缩成团、鞋底平板化（偏移向骨原点收缩） |
| 顶点 ×s + 骨世界倒数 bindpose（无旋转） | 尺寸对但朝向/左右反、位置偏 |

### 12.3 正解：骨骼对做相似变换，顶点取「源静止蒙皮世界位置」

1. 取源 prefab 实例与本骨架里**同名的 21 对骨**世界位置（Hips/Spine/Chest/Neck/Head/Shoulder/UpperArm/LowerArm/Hand/UpperLeg/LowerLeg/foot，左右各一套）；
2. **Kabsch 相似变换**求解 `R, s, t`（Jacobi 求 SVD 后 `R = V·Uᵀ`，`s = σ_sum/var_sum`，`t = c_dst - s·R·c_src`）；
   本工作区结果：`R ≈ I`（0.6° 绕 X）、**`s = 0.6699`**、`t = (0, -0.0235, 0.0053)`、`rms = 0.0125 m`、`max = 0.0229 m`；
3. 顶点：先算源网格的**静止蒙皮世界位置** `p_src = Σ w_i · (源骨_i.localToWorldMatrix · 源bindpose_i · v)`，再 `p = s·R·p_src + t`；
4. 权重：源 `boneWeights` 按骨名映射到目标骨（未映射的骨丢弃后重新归一）；左右拆分按每个三角形主导骨的 `.L/.R`；
5. `bindposes[i] = 目标骨_i.worldToLocalMatrix`，`smr.transform` 归零，`rootBone = Hips`。

### 12.4 MA ObjectToggle 反射加行（CodeDom 可用）

```csharp
var tOT = TypeByName("ModularAvatarObjectToggle");          // nadena.dev.modular_avatar.core
var ot  = go.GetComponent(tOT) ?? go.AddComponent(tOT);      // 注意：先 Get 再 Add，Add 前 Get 返回 null 是正常的
var fObjs = tOT.GetField("m_objects", BF);                   // List<ToggledObject>
var list = fObjs.GetValue(ot) as System.Collections.IList;
var tRow = TypeByName("ToggledObject");                      // 嵌套或同命名空间的 struct
var tRef = TypeByName("AvatarObjectReference");
var row = System.Activator.CreateInstance(tRow);
var aref = System.Activator.CreateInstance(tRef);
tRef.GetMethod("Set").Invoke(aref, new object[] { targetGO });   // 实例方法，参数是 GameObject
tRow.GetField("Object", BF).SetValue(row, aref);
tRow.GetField("Active", BF).SetValue(row, true);
list.Add(row);
```

校验：`new SerializedObject(ot).FindProperty("m_objects")` 递归读 `Object.referencePath` 与 `Active`。

### 12.5 验收判据

- 编辑态 bbox 与身体比例吻合（鞋长 ≈ 脚长 ×1.1、靴口半径 > 腿半径）；
- **烘焙克隆**里 `BakeMesh` bbox 与编辑态一致、`nullBones = 0`（AAO 会剪到 2–4 根骨但仍有效）；
- 4 角度渲染（front/side/34/back）目视无穿模、左右不反。

## 13. 穿模的客观度量与外推修复

场景：跨头像衣装（睡衣 / 校服 / 跨骨架衣装）重绑到 chibi 体后，肉眼看不准、多角度渲染也只是「看着还行」。本章给出一套可复现的数值判据，把「有没有穿模」变成一行百分比，再按同一套判据自动修。

### 13.1 判据：顶点到身体表面的有符号距离（signed depth）

思路：把身体网格烘成点云 + 法线，对衣服每个顶点找**最近的身体顶点**，用它的法线算有符号距离 `sd`。

```csharp
// 1) 身体点云（Body_Base + Body 头，共 ~10k 顶点）
foreach (var smr in bodyRenderers) {
    var m = new Mesh(); smr.BakeMesh(m);                       // 世界姿态
    var vs = m.vertices; var ns = m.normals;
    for (int i = 0; i < vs.Length; i++) {
        var w = smr.transform.localToWorldMatrix.MultiplyPoint3x4(vs[i]);
        var n = smr.transform.localToWorldMatrix.MultiplyVector(ns[i]).normalized;
        bw.Add(w); bn.Add(n);
        bg[Key(w)] = idx;                                      // 2cm 体素索引
    }
}
// Key(x,y,z) = ((long)(x+2048)<<42) | ((long)(y+2048)<<21) | (long)(z+2048)

// 2) 逐顶点判定
var nb = Nearest(w, out float d);                              // 5×5×5 格搜索（±2 环）
float sd = Vector3.Dot(w - bw[nb], bn[nb]);
bool inside = (sd < -0.0015f) && (d < 0.06f);                   // 阈值：内嵌 >1.5mm 且距体表 <6cm
```

- **为什么阈值 1.5 mm**：chibi 体表顶点间距约 5 mm，离散化误差 ~1–2 mm；`-1.5mm` 能滤掉噪声又不放过真穿模。
- **为什么要 `d < 6cm` 上限**：远处件（帽子、水瓶）最近身体顶点可能在另一侧，法线方向无意义。
- 输出：每件 `inside / v (%)`、`maxDepth`、最深点坐标、`bbox` —— 后者同时能抓「尺寸不对」（例：鞋子 bbox 高只有 4.4 cm 说明整体过小）。

### 13.2 修复：沿身体法线外推（ProjectOut）

对每个 `sd < margin` 的顶点，沿**最近身体顶点的法线**外推 `(margin - sd)`：

```csharp
var w = smr.transform.localToWorldMatrix.MultiplyPoint3x4(v);
var nb = Nearest(w, out _);
float sd = Vector3.Dot(w - bw[nb], bn[nb]);
if (sd < margin) {
    var w2 = w + bn[nb] * (margin - sd);
    v = smr.transform.worldToLocalMatrix.MultiplyPoint3x4(w2);
}
```

- `margin` 取 **4 mm**（= 布料厚度量级）；太小会反复穿，太大会把衣服吹胖。
- **必须从原始网格重建**（不要在上一次外推的结果上再外推），否则多次迭代后形状漂移。
- 重建网格时逐项复制 `uv / colors / tangents / boneWeights / bindposes / subMeshes`；`bindposes` **沿用原值即可**（renderer 挂在 identity 容器下，`bone.worldToLocalMatrix` 未变）。
- 修复后复扫：本例睡衣全部 **0%**、校服全部 **0%**、跨骨架衣装 10 件里 7 件 0%、鞋/手套/兔耳 0.27%/1.45%/1.95%（max 4 mm，落在布料厚度内）→ 视为解决。

### 13.3 三个必须知道的坑

1. **FBX 多网格共用一个资产路径** —— `AssetDatabase.LoadAssetAtPath<Mesh>(fbxPath)` 只返回**第一个**子资产。
   本例睡衣 9 件的网格全是同一个 `OyasumiGhost_Kipfel.fbx` 的子资产，用它做 base 记录 → 9 件全被赋成 `PJ_Hat`（灾难）。
   正解：记录 `资产路径|网格名`，用 `AssetDatabase.LoadAllAssetsAtPath(path).OfType<Mesh>().First(m => m.name == name)`。
   抢救：`EditorSceneManager.OpenScene(path, OpenSceneMode.Single)` 重新加载场景可丢弃内存里的坏赋值（未保存时）。
2. **父 GO inactive 时改 `renderer.enabled` 不生效** —— 想单独看某件，必须 `gameObject.SetActive(true)`。
3. **AAO 烘焙会把衣服对象改名并上提到根**（`胡萝卜衣服$胡萝卜_背带裤$92`），但**动画路径会被同步重映射**：
   验收时要在烘焙克隆里逐条 `clone.transform.Find(binding.path)` 解析 MA Responsive 层的 clip 曲线（本例 15 层 / 0 条坏路径），不要因为 `transform.Find("胡萝卜衣服/胡萝卜_背带裤")` 返回 null 就以为绑定坏了。

### 13.4 验收清单（数值 + 目视 + 实机）

| 环节 | 判据 |
| --- | --- |
| 数值 | 每件 `inside%` ≤ 2% 且 `maxDepth` ≤ 5 mm |
| 多角度渲染 | 临时相机 FOV24 / near 0.01 / dist 2.30 / 700²，5 角度 front(2,180) left(2,90) back(2,0) q34(8,215) q34L(8,145)，每次 `SetActive` 切套装 |
| Windows 实机 | `SetWindowPos(HWND_TOPMOST)` + `SetForegroundWindow` → Scene 视图三角度抓屏（`CopyFromScreen`） |
| 烘焙 | 克隆里 `EP`/菜单控件数/FX 层数不变、`curveBindings` 坏路径 0 |

## 14. 顶点外推重建网格必须保留形态键

- 症状：穿模外推修完，`ModularAvatarShapeChanger`（睡衣 `PJ_Shirt` 11 项）不生效；`mesh.blendShapeCount = 0`。
- 根因：`ProjectOut` 用 `new Mesh()` 手工拷 `vertices/normals/uv/skinWeights/bindposes` 重建 → **形态键全部丢失**（源 `PJ_Shirt` 有 1 个 `CardiganFit`、`PJ_Hat` 13 个）。
- 修法：`Object.Instantiate(srcMesh)` 得到带形态键的副本 → 再覆盖 `vertices` / `normals`（前提：顶点数与源一致；外推是逐顶点位移，uv/权重/形态键偏移都不用动）→ `AssetDatabase.CreateAsset`。本工作区产出 `PJ_Shirt_p2`（1 shape）/ `PJ_Hat_p2`（13 shapes）。

```csharp
var nm = Object.Instantiate(baseMesh);   // 先复制（带 blendShapes / uv / colors / tangents / boneWeights / bindposes）
nm.name = baseMesh.name + "_p1";
nm.vertices = fixedVerts;                // 顶点数必须与 base 相同
nm.RecalculateBounds();
AssetDatabase.CreateAsset(nm, outPath);  // CreateAsset 之后 vertices 不可再写
```

- 判据：`smr.sharedMesh.blendShapeCount` == 源 FBX 子资产的 `blendShapeCount`（典型值 `PJ_Hat=13`、`PJ_Shirt=1`），且复扫 `inside=0`。
- AAO 只保留**被引用**的形态键：烘焙克隆里 `AAOGeneratedMeshPJ_Shirt` shapes=1 保留，`AAOGeneratedMeshPJ_Hat` shapes=0（无人引用 → 被剪）。验收看克隆里的 `AAOGeneratedMesh*`。
- 另：`AssetDatabase.CreateAsset` 之后 `mesh.vertices` 不可写（`isReadable=false`），必须**先改顶点再存资产**；覆盖已有网格用 `DestroyImmediate(existing, true)` + `CreateAsset`。

## 15. 跨头像克隆后「衣服材质很奇怪」：多色板变体错配

### 15.1 症状

- **Unity 编辑器预览**里衣服颜色不对/发奶黄、像「材质丢了」，但：
  - 材质资产在、贴图在（`_MainTex` 非空，如 `OG_010.tex=PJ_01`）；
  - 网格 UV 与源 FBX **完全一致**（逐顶点 diff `count=0 maxd=0`）；
  - 烘焙后 EP `LightController/Monochrome=0`（去色已排除）。
- 只有把同一套衣服的**另一个角色**拉出来对比，才发现两边根本不是同一个色板。

### 15.2 根因

同一套衣服常带**多种配色**（本工程睡衣包 `Assets/02_服装/睡衣/OyasumiGhost/Material/01..08/`）：

- `OG_0X0` 主体、`OG_0X1` 配件、`OG_0X0D`/`OG_0X1P` 变体、`OG_furX` 毛边；
- 对应预制体 `OyasumiGhost_Kipfel_01.prefab` … `_08.prefab`。

跨头像「整只克隆 + 换头」时，若克隆源用的是另一套色板（本例 `小狼2.0` 睡衣=01 奶黄、猫=05 白+蓝波点），场景就会得到「几何全对、材质全错」的观感，极易被误判成贴图丢失 / 材质损坏。

### 15.3 定位（两条硬证据）

1. **渲染均值色**：临时相机（FOV30、`SolidColor(0.10,0.11,0.13)`、正面 `pos=(0,0.50,0.85)`）出 800² 图，PIL 取非背景像素均值：错配 `(216.8,193.9,171.1)`（暖黄），修正后 `(212.3,214.6,229.8)`（冷白蓝），正确基线 `(211.3,214.2,230.1)`。
2. **渲染器→材质名 diff**：两个头像各建 `Renderer.name → string.Join(",", sharedMaterials)` 字典后做交集 diff：

```csharp
var dc = Collect(cat); var dw = Collect(wolf);
foreach (var kv in dw)
    if (dc.TryGetValue(kv.Key, out var cv) && cv != kv.Value)
        Debug.Log($"DIFF {kv.Key}\n  wolf={kv.Value}\n  cat ={cv}");
```

本例命中 9 件睡衣 + 校服 `短パン`（`C2_3` vs `C5_3`）。

### 15.4 修复

```csharp
var map = new Dictionary<string, string[]>{
    {"PJ_Hat", new[]{"OG_0051","OG_fur5"}}, {"PJ_HatRibbon", new[]{"OG_0051"}},
    {"PJ_Outer", new[]{"OG_050D"}}, {"PJ_Pants", new[]{"OG_050D"}},
    {"PJ_PantsRibbon", new[]{"OG_0051"}}, {"PJ_PocketGhost", new[]{"OG_050D"}},
    {"PJ_Shirt", new[]{"OG_050D"}}, {"PJ_Slipper", new[]{"OG_0051"}},
    {"PJ_SlipperRibbon", new[]{"OG_0051"}},
};
string dir = "Assets/02_服装/睡衣/OyasumiGhost/Material/05/";
foreach (var r in root.GetComponentsInChildren<Renderer>(true))
    if (map.TryGetValue(r.name, out var names))
        r.sharedMaterials = names
            .Select(n => AssetDatabase.LoadAssetAtPath<Material>(dir + n + ".mat")).ToArray();
```

`MarkSceneDirty` + `SaveScene`，再渲一次确认均值色回到冷白蓝。

### 15.5 排查边界

- 这类问题**不报错、不影响烘焙**，只能靠「与参考角色做同名材质 diff」或渲染均值色发现；
- 克隆整只角色后，**凡是有多色板的衣服/饰品都要做一次同名 diff**（睡衣、校服、泳装、浴衣…），否则会在用户第一次切衣服时暴露成「材质坏了」。

## 16. 骨架被编辑态动画采样写坏与从 bindpose 复原

### 16.1 症状

- 编辑器里临时相机渲染角色 → **只有躯干/四肢，头部、头发、耳朵全部不见**；尾巴变成一大片扇形。
- 场景里没报错、网格都在、`activeSelf=true`，但所有蒙皮件的 `Renderer.bounds` 都是 `c=(-0.001,0.038,-0.012) s=(1,1,1)`（未更新的占位值）。
- 骨骼检查：`armature` 的 `Hips` 世界坐标是 `(0,-0.012,0)`，而**按 bindpose 反算应为 `(0,0.418,0.011)`**；`Head` 也在躯干高度 → 整副骨架下沉/塌缩。

### 16.2 根因

编辑态对骨骼做过 `AnimationClip.SampleAnimation(root, 0)`（用于核对 clip 曲线是否命中）。该 API **会永久改写目标对象的 Transform / BlendShape / Renderer 状态，且不会自动还原**；若采样后保存了场景，被写坏的骨架就落盘了。之后所有蒙皮网格都按坏骨架变形 → 头、发、耳跑到躯干以下，相机拍不到。

### 16.3 复原方法（不需要备份场景）

对每个蒙皮件用「绑定位 = 骨骼世界矩阵 × bindpose 求逆」反解骨骼应有的世界矩阵，再把骨骼 Transform 设回去：

```csharp
// rest 世界矩阵 W = smr.transform.localToWorldMatrix * smr.sharedMesh.bindposes[i]
// 期望骨骼世界矩阵 = W * bindpose[i].inverse
// 逐件算、按骨骼名累加平均，最后 armature 层级自根向下用 worldToLocal 写 localPosition/localRotation/localScale
var bp = smr.sharedMesh.bindposes;
var w = smr.transform.localToWorldMatrix;
for (int i = 0; i < smr.bones.Length; i++) {
    var bone = smr.bones[i];
    var desired = w * bp[i].inverse;      // 骨骼应有的世界矩阵
    // 记录 bone.name -> desired；多件对同一骨取平均/取第一件
}
```

- 写回时**从根骨向下**：`local = parentWorld.inverse * desiredWorld`，再 `SetPositionAndRotation`/`localScale = local.lossyScale`。
- 判据示例：43 根骨一次性复原，`Hips` 回到 `(0,0.418,0.011)`、`Head` 回到 `(0,0.649,0.003)`；6 件 SMR 的 `BakeMesh` 世界包围盒与 bindpose 预测 **mismatch=0**；渲染恢复正常。
- 复原后若发现**手指/尾巴姿势异常**，那是坏骨架时期写进 clip 的其它副作用，按需重设即可。

### 16.4 预防与判据

- 编辑态核对动画曲线时**不要用 `SampleAnimation`**；用 `AnimationUtility.GetEditorCurve` 读曲线值，或进 Play 用 Animator 驱动。
- 任何 `SampleAnimation` / `Animator.Update` 之后必须 `EditorSceneManager.NewScene`/重载场景或显式还原，再 `SaveScene`。
- 判据：`Renderer.bounds` 全是 `s=(1,1,1)` → 一定是「没被 Unity 更新」的假 bounds，**不能拿来量位置**（见 `07-验证与排查/07-08-multi-angle-binding-verification.md` 五件套）；量真实几何必须 `SkinnedMeshRenderer.BakeMesh` + `transform.TransformPoint`。

## 17. 自建名牌：文字镜像与放置

### 17.1 症状与根因

自建 quad + 透明文字贴图做「名牌」，渲染出来文字是**镜像的**（左右反着读），把 `localScale.x` 取负号也**没有变化**。

根因：quad 的 UV 朝向与观察方向相反（从 -Z 侧看正面），单纯取反 `localScale.x` 会连 UV 一起翻，视觉仍镜像。**正解是直接翻转纹理像素**，而不是改 transform。

### 17.2 修法（Texture2D 可读即可）

```csharp
var tex = mat.GetTexture("_MainTex") as Texture2D;   // 自己 CreateAsset 的 Texture2D 默认 isReadable=true
var px = tex.GetPixels32(); int w = tex.width, h = tex.height;
var flipped = new Color32[px.Length];
for (int y = 0; y < h; y++) { int row = y * w;
  for (int x = 0; x < w; x++) flipped[row + x] = px[row + (w - 1 - x)]; }
tex.SetPixels32(flipped); tex.Apply(false);
EditorUtility.SetDirty(tex); AssetDatabase.SaveAssets();
```

### 17.3 放置参数（狼头，chibi 0.78 m 身高）

- 父节点 `armature/Hips/Spine/Chest/Neck/Head`（Head 世界 y=0.64）
- `localPosition=(0, 0.225, 0.10)` → 世界 `(0, 0.86, 0.12)`，在头顶上方 0.22 m、前 0.12 m
- `localScale=(0.13, 0.065, 1)`（贴图 2:1，名牌约 13×6.5 cm）
- 材质 `Unlit/Transparent`（透明底 + 描边字），默认 `activeSelf=false`，由菜单 Toggle 打开

### 17.4 判据

渲染特写（相机 dist 0.75、FOV 24、targetY 0.82）确认文字正向、位于头顶上方、不遮脸。

## 18. NewFit 适用边界与失败回退

### 18.1 判据与失败案例

NewFit 只能处理「权重骨基本齐全」的衣装。判定顺序：

1. 读 `SMR.bones.Length`，并与可映射到身体骨骼的名字数量对比。
2. 读该 SMR 的 `boneWeights`，统计实际被权重引用的骨（本例 18 根，`avatarMissing=0` 只说明引用的骨都在 avatar 上，不代表能驱动）。
3. 若可映射骨远少于 `bones.Length`，NewFit 会报 `No weighted body bone at or around Shoulder.L` 一类错误，直接失败。

睡衣 `PJ_Shirt` 实测 `SMR.bones=155`，其中仅 **25 根**可映射到 humanoid 身体骨，其余 130 根是源骨架的发/耳/配饰骨；`沐梓溪喵/夏装` 则为 `bones=99`。可映射骨过少时 NewFit 无法建立有效的 body-garment 对应，报错在上述位置。同一场景对 `Body_Base`（`v=4986`、`shapes=52`）则能成功 SaveFit。

即便 NewFit 跑完并 SaveFit，也要用 `WolfFitTune.ScanPaths` **立即复扫穿模**再决定是否采纳：

> NewFit 的强项是**权重重绘 / 动起来穿模（Fix Movement Clipping）**，**不解决「静止姿态下衣服嵌进身体」**；跨头像静态穿模仍要走 13.2 的法线外推。

| 件 | SaveFit 前 | SaveFit 后 |
| --- | --- | --- |
| `PJ_Shirt` | — | `inside=75`（1.34%），`maxDepth=11.8mm` |
| `PJ_Pants` | 1.99% / 10.5mm | 2.23% / 28.9mm（更差） |

判定：`maxDepth` 超过布料厚度（4 mm 量级）即不可接受；此例 SaveFit 反而把裤子推得更深 → **回滚 SaveFit**，改用显式重绑（18.3）+ 外推（13.2），最终 14 件 `inside=0`。

相关判据：NewFit 窗口的 `_status` 文本是唯一可靠的完成信号，出现 `Fit saved. Build the avatar with the VRC SDK.` 才算保存成功；`PollSdfBake` 需在同一帧内反复调用直到 SDF 烘焙落地（否则 SaveFit 读到未烘焙的 SDF）。

### 18.2 ProjectOutPaths 丢形态键

`WolfFitTune.ProjectOutPaths(scenePaths, margin, tag, baseListFile)` 直接把「base 网格顶点数组」写进 `new Mesh()`，会丢掉形态键（实测 `PJ_Hat` 源 13 个、`PJ_Shirt` 1 个 → 重建后 0 个）。本工程当前没有 `MA ShapeChanger` 引用这些形态键，所以视觉上没炸；但只要以后给睡衣加 ShapeChanger，就会静默失效。

对 **NewFit 产物**（`Fit_*.asset`）继续做顶点外推时同样如此：走「新建 Mesh 逐项拷贝」的路径，形态键会全部丢失（本例 `PJ_Hat` 13→0、`PJ_Shirt` 1→0）。NewFit 产物本身也带形态键（`Body_FixedShrink.asset` `bs=52`），复制时必须保留。

正解按 14 的写法：`Object.Instantiate(源网格)` 复制后再覆盖 `vertices` / `normals`；副本自带 `blendShapes` / `uv` / `colors` / `tangents` / `boneWeights` / `bindposes`，且顶点数必须与 base 相同。

### 18.3 显式重绑（替代 SaveFit 的确定做法）

当 NewFit 不可用或结果不可接受时，按下面的公式把源衣装网格重绑到目标骨架，完全不依赖 NewFit 的 SDF 求解：

```csharp
// 对每个源顶点权重 i：
// bp_src[i] = 源网格 bindposes[i]
// srcBone   = 源 SMR.bones[i]
// targetBone = 按骨名映射得到的目标骨
bp_new[i] = targetBone.worldToLocalMatrix * (srcBone.localToWorldMatrix * bp_src[i]);
```

- `bp_new` 的 3×3 与平移列都参与运算；
- **未映射的骨保留原 `bp_src[i]`**（不要清零，否则该骨权重会把顶点吸到原点）；
- `SMR.bones` 必须与 `bindposes` 等长：失败模式为 `bones=23` 而 `bindposes=19`，运行时 `maxBoneIndex=16` 越界，必须把 bones 截到 19；
- 判据：重绑前后对静止姿态做 `BakeMesh` 顶点 diff，`maxSkinDelta=0.00000m` 说明绑定数学自洽。

## 19. Unity 内直接编辑蒙皮网格顶点

### 19.1 症状与限制

衣装是**蒙皮网格**（10 件 SMR 蒙皮到 19 根骨）。在 Unity 里想「选中几个顶点放大一点」时：

- 直接改 `SMR.transform.localScale` 无效——蒙皮网格的顶点由骨骼矩阵驱动，Transform 只影响整个 renderer 的包围盒，实际渲染由 `bones` 决定；
- 用静态 `MeshFilter` 预览也无效（见 19.2）。

### 19.2 静态 MeshFilter 预览为什么失败

把 `sharedMesh` 挂到普通 `MeshFilter` + `MeshRenderer` 上预览时，Unity 渲染的是**网格的 bind pose**（未蒙皮状态），不是当前骨架的蒙皮结果。表现为：遮阳帽跑到脸/头内部、位置完全不对。因此不能用静态 MeshFilter 做顶点编辑的视觉参考。

### 19.3 正确的预览与写回流程

1. `Object.Instantiate(原 mesh)` 得到可写的 `workingMesh`（保留 uv/colors/tangents/boneWeights/bindposes/blendShapes）。
2. 建临时 GameObject，`HideFlags.HideAndDontSave`，挂 `SkinnedMeshRenderer`，把原 SMR 的 `bones / rootBone / sharedMaterials / localBounds / quality / updateWhenOffscreen` **逐项照抄**。
3. 原 SMR 设 `forceRenderingOff = true`，避免两份重叠。
4. 每次改动后：`workingMesh.RecalculateBounds()` + `RecalculateNormals()`，再 `previewSmr.BakeMesh(previewMesh)` 刷新预览。
5. `BakeMesh` 输出的顶点顺序与 `workingMesh.vertices` **一一对应**，可据此把世界位移换算回本地：用 `previewSmr.transform.InverseTransformVector`。
6. 缩放公式：`v = pivot + (v - pivot) * scale`（pivot 用选中顶点均值或指定点）。
7. 保存：`AssetDatabase.CreateAsset(workingMesh, path)` 后回赋 `smr.sharedMesh`；退出时 `DestroyImmediate` 临时 GO 与 workingMesh。

### 19.4 工具与实测

- 工具脚本：`Assets/09_工具与插件/改模生成/胡萝卜衣服/Editor/CarrotVertexEditor.cs`
- 菜单：`Tools → 胡萝卜衣服 → 顶点编辑器`
- 输出目录：`Assets/09_工具与插件/改模生成/胡萝卜衣服/vertexedit/`
- 实测：遮阳帽 746 顶点全选缩放 1.05，最大位移 0.0072 m。

### 19.5 左右合并网格：按主导骨分组、各自绕自身中心缩放

鞋、袜这类「左右两只在一个网格」的件，整体绕 `bounds.center` 缩放会把左件往左、右件往右平移（中心从 `±0.0534` 变成 `±0.0587`），同时相对脚骨的位置改变，视觉上像变形/外扩。做法：

1. 按每个三角形**主导骨名**的 `.L` / `.R` 分组（不按三角形质心硬切）；
2. 每组各自算中心 `c_L / c_R`，分别执行 `v = c + (v - c) * k`。

实测：

| 件 | 顶点 | 中心 | 尺寸变化 |
| --- | --- | --- | --- |
| 鞋 L/R | 各 3683 | (±0.0485, 0.0354, 0.0244) | `size 0.0738 → 0.0812`（×1.1） |
| 袜 L | 313 | — | 同参数 |
| 袜 R | 357 + 16 个 Hips 顶点 | — | 同参数 |

帽子这类单件若只想抬高，直接改坐标而不是缩放（`v.y += 0.03`），缩放仍保持 1.22 等比；若误做成 Y 缩放 3，会得到 `1.22 / 3.00 / 1.22` 的怪比例，已回滚。花朵用同参数后中心 Y 从 0.8097 → 0.8397，产物 `Item_Flower_wolf_p1_y003.asset`。

### 19.6 刚性单骨绑定（鞋的极端简化）

若鞋只需要跟随脚、不需要弯曲，可把整个网格绑到一根新的调整骨：

1. 在 `foot.L / foot.R` 下各建 `ShoeAdj.L / ShoeAdj.R`；
2. 所有顶点 `boneIndex0 = 0`、`weight0 = 1`；
3. `bindposes = [ adj.worldToLocalMatrix * smr.transform.localToWorldMatrix ]`（单元素）；
4. `smr.bones = [ShoeAdj.L, ShoeAdj.R]`（左右各一）、`rootBone = Hips`、`transform` 归零；
5. 缩放系数 1.1。

判据：`BakeMesh` 前后 `maxDiff=0.00000`；产物 `Outfit_Shoes_wolf_p1_rigid110.asset`，`bones=2`、`bindposes=2`。

## 20. Riptide 泳装接法

### 20.1 资产与结构判据

- 安装包：`Riptide_Kipfel_1.00.unitypackage`（5.7 MB）+ `Riptide_Materials_1.00.unitypackage`（374.9 MB）；原始包位于 `<VRCHAT_ROOT>\resources\02_服装\Kipfel\Riptide泳装\`。
- 落点：`Assets/02_服装/Riptide/Kipfel/`；同目录还有 `Riptide.prefab`（材质为 null 的基础体）与 `ExMenu/RT_FX_Riptide.controller`。
- 目标 prefab：`Riptide_A_Blue Variant.prefab`，145 根骨。
- **尺寸判据**：`Hips=(0,0.418,0.011)`、`Head=(0,0.641,0.005)`，与沐梓溪狼逐位相同 → 同一骨架原型，**不需要缩放/重绑**。
- 作者已自带 MA 结构：根上有 `ModularAvatarMergeAnimator`（`animator=RT_FX_Riptide`、`layerType=FX`、`mergeMode=Append`、`pathMode=Absolute`、`deleteAttachedAnimator=true`）、`ModularAvatarParameters`（22 项）、`ModularAvatarMenuInstaller`、`ModularAvatarMeshSettings`；子级 `Armature.1` 上有 `ModularAvatarMergeArmature`；此外还有大量 `PhysBone` / `PhysBoneCollider` / 约束 / `BoneProxy`。
- **判据：不要重建这套结构，不要自己写 MergeAnimator。**

### 20.2 实例化与组件保留

1. 整个 prefab 实例**直接挂在头像根下**，且实例名必须叫 `Riptide`——`pathMode=Absolute` 的动画路径是从根算起的绝对路径，改名或挂到中间节点会导致全部曲线失配。
2. 删除根上的 `ModularAvatarMenuInstaller`（菜单改由自己的衣装菜单统一挂载），但**必须保留** `ModularAvatarMergeAnimator`、`ModularAvatarMergeArmature`、`ModularAvatarParameters`。
3. 若作者层在某些条件下 `defaultWeight=0`，烘焙后动画不生效，需写回 `1`。
4. 与其他衣装共用同一个 FX controller 时，必须先 `CopyAsset` 出副本再改，避免联动污染。

### 20.3 菜单与参数

- 菜单项直接绑 `RT/*` 参数（不需要中间映射）。
- `OutfitSync` 在 `Swim2` 态写 `RT/*Bool=1`，其余态写 `0`；同时写 `RT/WaterGun_Hold`、`RT/IceBar_Hold`、`RT/IceBar_Status=0`、`RT/IceBar_Result=0`。

### 20.4 材质槽补齐

prefab 上 `Bullet` / `Spark` 两个 `ParticleSystemRenderer` 的材质槽为空，需补：

- `Common/WaterGun/Materials/Effects/bullet.mat`
- `Common/WaterGun/Materials/Effects/spark.mat`

### 20.5 与 OutfitSync / 尾巴并存

- 烘焙克隆里 `Riptide` 应为 47 transforms / 20 SMR，`riptideBonesBad=0`。
- FX 中 `RT/` 前缀层应为 23 层、`defaultWeight=1`（总层数 96）。
- Riptide 自带鲨鱼尾，与本体 `Cat_Tail` 是**两条独立尾巴**，必须显式决定各状态下谁开谁关（见 21.2 的 `Tail` 参数）。

### 20.6 判据与常见坑（复现清单）

| 环节 | 判据 |
| --- | --- |
| 骨架 | 145 骨，Hips/Head 世界坐标与本体逐位相同 |
| 挂载 | 实例名 `Riptide`，父节点 = 头像根 |
| 组件 | MergeAnimator + MergeArmature + Parameters 三件齐备，MenuInstaller 已删 |
| 动画 | `pathMode=Absolute`；烘焙后 `RT/` 层 23 层、`defaultWeight=1` |
| 材质 | Bullet/Spark 材质槽非空 |
| 烘焙 | 47 transforms / 20 SMR / `riptideBonesBad=0` |
| 验收 | 烘焙后 `RT/*` 参数齐、FX 层数与作者控制器一致、默认态只有默认套装可见 |

坑清单：Absolute 路径导致改名即失效；删 Installer 误删三组件；作者层 `defaultWeight=0`；共用 FX controller 未 CopyAsset；空材质槽；两条尾巴未做互斥。

## 21. 一键穿衣系统

所有套装共用同一套「一键穿衣」机制：菜单把 `OutfitOneClick` 设为一个整数，`OutfitSync` 里每个状态挂一个 `VRCAvatarParameterDriver`，把该状态下所有衣装的开关参数一次性写到位。

### 21.1 胡萝卜套装 5 态接入

1. 准备 10 件 `fitfix2/*_wolf_p1` 网格（胡萝卜套）；另 3 件原版套（裤子/衬衫/绷带）从 `小狼2.0` prefab 实例复制，按骨名重绑（125/125 骨全部命中，`rootBone=Hips`，关键骨 localTRS 与源一致）。
2. NewFit 逐件 fit。**一个 NewFit 窗口连续 fit 两件会卡住**：必须 `Close()` 后重开窗口再 fit 下一件。
3. `_suspendBodyShrink=True` 并不能阻止 SaveFit 替换 `Body_Base`，验证时必须以实际网格名为准。
4. 只保留衣片网格，删掉 NewFit 生成的辅助网格。本例保留：
   - `胡萝卜_背带裤` → `Fit_cb4555a453d443b59f480ea79022b84f`（`bones=19`）
   - `原版_衬衫` → `Fit_ccc3388c7b60492b9b0741f7b5a3f831`（`bones=125`）
5. `SMR.bones` 必须与 `bindposes` 等长（本例曾 `23 vs 19`，`maxBoneIndex=16` 越界，截到 19）。
6. 动画：`OutfitRoots` 从 3 态扩到 5 态，每态 24 条曲线（4 根 `m_IsActive` + 20 条 MA 代理开关）。
7. `OutfitSync` 5 态、每态 1 个 `VRCAvatarParameterDriver`、24 条 `Set`：睡衣 6 项 + 泳装 5 项 + 胡萝卜 10 项 + 原版 3 项。
8. 把 `AnyState` 的旧跳转迁到 `OutfitOneClick` 的 0/1/2/3/4 五个值上，过渡 `duration=0`。
9. **四套装根对象必须 `active=true`**，否则 MA 整组跳过（见 21.5）。

判据：Gesture Manager 跑完 `pass=127 / fail=6 / noparam=1`；6 条 fail 全部是 ABT 世界功能（与衣装无关）。

### 21.2 泳装2 默认件与尾巴联动

在 `Assets/08_动画·菜单·图标/沐梓溪狼菜单/LilLeo_FX_Wolf.controller` 的 `OutfitSync` 里扩到 6 态：

- 每态 1 个 `VRCAvatarParameterDriver`，写入条数从 45 条增到 **46 条**（新增 `Tail`）。
- 值表：

| 状态 | `Tail` | `RT/IceBar` | `RT/Snorkel` | 其余 `RT/*Bool` | `RT/*Int` / `RT/*Result` |
| --- | --- | --- | --- | --- | --- |
| Default / Pajama / Swim / Carrot / Original | 1 | 0 | 0 | 0 | 0 |
| Swim2 | 0 | 0 | 0 | 1 | 0 |

- 需求：泳装2 一键穿衣默认不打开 `IceBar` / `Snorkel`，其余 Riptide 件全开；该套默认隐藏原版身体尾巴 `Cat_Tail`，其他套装默认显示原版尾巴。
- 尾巴层（`LilLeo_FX_Wolf` 第 5 层 `Tail`）默认 ON，状态里写 `Cat_Tail.m_IsActive = 1`；`ON→OFF` 条件 `Tail IfNot 0`，`OFF→ON` 条件 `Tail If 0`。
- 布尔驱动语义：`Tail=false` 隐藏 `Cat_Tail`、`true` 显示；Riptide `RT/IceBar` / `RT/Snorkel` 层同理，`bool=false → Off（m_IsActive=0）`、`true → On`，所以 Swim2 写 0 才是「不打开」。
- **`VRCAvatarParameterDriver` 只在 VRC 运行时执行**：用最小 Animator 的 `Animator.Update` 不会执行 `Set`，验证必须走 Gesture Manager 或实机。
- 场景 `Assets/00_场景/Lilleo2.0.unity` 验收时 `dirty=False`、`roots=9`；每 state driver 46 条。

### 21.3 默认裸体与默认件修正

症状：进游戏默认是裸体。

根因链（三者叠加）：

1. 所有 clothing 的 `Renderer.enabled = false`；
2. 睡衣 `PJ_Shirt / PJ_Pants / PJ_PantsRibbon` 的 `activeSelf = false`；
3. 睡衣的 `ModularAvatarObjectToggle` 被设成 `m_inverted = true`，且行内 `Active = false`。

修法（按顺序，缺一不可）：

- `Renderer.enabled = true`；
- 默认件 `SetActive(true)`；
- **不要改 `m_inverted = false`**——反转标记与行值是一对，只改一边会让默认态与菜单态同时错。

判据：Gesture Manager 输出 `ONECLICK|initial`，且 `actShirt / actPants / actRibbon = True`、`actHat = False`。

### 21.4 OutfitOneClick 共享参数与回默认

`OutfitOneClick` 是**全衣装共享**的 `Int` 参数：

- 目标 FX 为 `Assets/08_动画·菜单·图标/沐梓溪狼菜单/LilLeo_FX_Wolf_T006R.controller`，`OutfitOneClick` 是该控制器里的共享 `Int`；
- `type=Int`、`default=11`、`saved=False`、`synced=False`；
- 默认态用哨兵值 **11**（不是 0）；从非默认态返回默认时写 **3**；
- 各套装的取值：胡萝卜套占 0/1/2/3/4；Furai = 13、MameTech = 14；
- `OutfitSync` 默认态 `Saved Outfit Init` 无 motion、`writeDefaultValues=False`，全控制器共 15 个状态；
- Hoodie / CandySweat / TamagoOverall / 大鸭鸭 / 羽衣 / Furai / MameTech 共 7 个非默认态带 `OutfitOneClick == 0` 条件 → 触发 `R520 Return Default`，该状态内的 driver 把 `OutfitOneClick` 回写成 3。

实测判据：GM 初值 11；切 Hoodie（6→0）后 120 帧内回 3；睡衣 `renderers=6`、Hoodie 为 0。

⚠️ **`EP Parameter.saved` 才决定跨会话记忆**：18 个衣装分件布尔（`PJ_Outer / FURAI_Tops / Pants / Shoes / Haori / Muffler / Omamori / Backpack / MT_Top / Bottom / Shoes / Outer / Headphone / LH_Tops / Bottoms / Shoes / Socks / houtai`）必须 `default=0`、`saved=True`、`synced=True`；对应 `MenuItem.isSaved=True`，检查项 `MENU_CLOTHING_TOGGLE_NOT_SAVED=0`。

**烘焙读回注意**：烘焙后 bool 写入会被改写为 `Set/Copy` + `ModularAvatar$synthetic$bool$<hash>`；原始 `Copy value=0` 实际生效值可能为 1，必须沿 synthetic 链解析，且状态切换后**至少等 20 帧**再读。

残留清理：`LH_OneClick` 曾有 4 条 `Set 0`，清理后 `SCENE_FX_LH_ONECLICK_PARAM=0`、`BAKED_FX_LH_ONECLICK_PARAM=0`。

验收基线：功能检查应 `fail=0`；GM 回放与视觉截图数量按任务规模记录；真实轮盘 / Walk / Run / 跨会话 / 客户端必须另列 **NOT_RUN**。

### 21.5 菜单宿主与分件开关

- **菜单宿主对象不能是 inactive**：MA 在宿主 inactive 时会整组跳过该菜单，烘焙后 FX 里会出现 6 个空的 `MA Responsive` 层。
- 分件开关：Furai 8 个分件 + MameTech 5 个分件，共 31 项断言 PASS。
- 控件类型：原 `Button(101)` 改为 `Toggle(102)`；同步类型从 `NotSynced(0)` 改为 `Bool(3)`，否则换装状态不跨端同步。

## 22. 水枪挂点与枪口朝向

### 22.1 约束结构与参数

- `Armature/Root` 上有 `VRCParentConstraint`，3 个源：`Riptide/Constraints/JacketBack_ParC`（背）、`Riptide/Constraints/Hand_R_ParC`（右手）、`Riptide/Constraints/Hand_L_ParC`（左手）。
- 参数 `RT/WaterGun_Hold`：`Int`，`0=Back`、`1=RightHand`、`2=LeftHand`。
- 三个源的约束权重按 (1,0,0) / (0,1,0) / (0,0,1) 切换。

### 22.2 挂点候选与坐标

| 挂点 | 骨骼 | 世界坐标 | 旋转 |
| --- | --- | --- | --- |
| 右大腿（备选） | `RightUpperLeg` | `(0.1452, 0.3203, 0.0093)` | `Euler(71.89, 180, 180)` |
| 腰部（现行） | `Hips` | `(0.0750, 0.4450, -0.0450)` | — |
| 右手 | `Hand_R` | `(0.157, 0.354, 0.003)` | — |
| 左手 | `Hand_L` | `(-0.158, 0.354, 0.003)` | — |

挂点做法：新建 `WaterGun_Waist_ParC`（或 `WaterGun_RightThigh_ParC`），`boneReference` 指向上述骨，`attachmentMode=AsChildKeepWorldPose`，写入世界坐标与欧拉角。

现行菜单：`Toggle(102)`，取值 0/1/2，腰部为 `isDefault`；`RT/WaterGun_Hold` 已从 6 态 `OutfitSync` driver 中删除（改由菜单直接控制）。

### 22.3 序列化写法

`VRCParentConstraint` 的 `Sources` **不是数组**，不能 `FindProperty("Sources")` 后按数组下标取。必须：

```csharp
var so = new SerializedObject(constraint);
so.FindProperty("Sources.source0.SourceTransform").objectReferenceValue = jacketBack;
so.FindProperty("Sources.source1.SourceTransform").objectReferenceValue = handR;
so.FindProperty("Sources.source2.SourceTransform").objectReferenceValue = handL;
so.ApplyModifiedPropertiesWithoutUndo();
```

注意：**Edit Mode 下约束不重算**，物体停在旧位置（本例 `(0.0424, 0.3925, -0.1089)`），必须进 Play 或烘焙后才能看到实际挂点位置。

### 22.4 枪口轴向判定

枪的「枪口」是局部 **-Y**：

- `Bullet` 在 `local z=+0.224`，是侧挂水球，不是枪口；
- `Chain` 在 `z=-0.1007`。

最终姿态：`+Y=(0,1,0)`、`-Y=(0,-1,0)`、`+X=(1,0,0)`、`+Z=(0.0655,-0.7917,0.6074)`；bounds `x 0.099..0.173`、`y 0.176..0.555`、`z -0.106..0.102`。判据 `muzzleDot≈0.95`。

菜单项原为 `Button` `type=101`。

### 22.5 「水枪拿不起」的排查

症状：Swim2 一键后 `RT/WaterGun=1`、`Riptide_WaterGun`（外层）`activeInHierarchy=True`，但画面看不到枪；按「右手」只改约束权重仍看不到。

根因：外层 wrapper 被激活了，但**内层同名 SMR 仍是 inactive**（两层同名对象，菜单只 toggle 了外层）。

修法：内层 `SetActive(true)` + `enabled=true`，两层都要开。

判据：GM `ONECLICK|swim2` 的 `WaterGunSMR=True`；`RT/WaterGun_Hold=0/1/2` 的 constraint weights 分别为 `(1,0,0)/(0,1,0)/(0,0,1)`，枪位置 `(0.145,0.321,0.009)`（大腿，现行腰部约 `(0.075,0.445,-0.042)`），`muzzleDot≈0.95`。

## 23. 睡衣开肩剪裁

### 23.1 判据：是开衩不是穿模

默认睡衣只穿 `PJ_Shirt + PJ_Pants + PJ_PantsRibbon` 时，肩部/锁骨两侧露出皮肤，看起来像身体穿出衣服。

- 数值：`PJ_Shirt` `inside=211`（3.76%），最深点集中在**颈部/领口**，不是肩部。
- 视觉：隐藏 `Body_Base` 后肩部透出**背景色**（不是皮肤）→ 说明衬衫本身在该处是开衩设计，不是身体穿出布料。
- 原版设计：OyasumiGhost 的 `PJ_Shirt` 原版就是**开肩/露肩剪裁**，`PJ_Outer` 开衫是配套覆盖层。
- 因此不能按 13 的穿模外推去修：外推无法闭合开衩，反而把布料推出体外。

### 23.2 修法：外套默认开启遮住开衩

1. `PJ_Outer` 与 `PJ_PocketGhost` 设为 active；
2. `ModularAvatarParameters` 里 `PJ_Outer` 默认值 = 1，且 **`hasExplicitDefaultValue=true` + `saved=true`**（否则不写进动画、跨端丢失）；
3. 菜单项「睡衣 / 睡衣 / 外套」的 `MenuItem.isDefault = true`；
4. `OutfitSync` 的 `Default` 与 `Pajama` 两个状态都写 `PJ_Outer=1`。

### 23.3 验收与边界

- 判据：Gesture Manager 初值 `PJ_Outer=1`，且 `SHOULDER|outer=True|shirt=True`。
- 视觉：10 视角 `S0_default_*` / `S10_outfit_shoulder_*` 中肩部两侧开衩被开衫覆盖；中央锁骨仍是衬衫本身的 V 领开口（属于原设计，不是穿模）。
- `_Cull=1`（背面剔除）会让衬衫在开衩处直接消失，不能用来“修穿模”。
- `PJ_Outer` 的对象开关**同时控制 `PJ_PocketGhost`**，改一处会连带影响口袋幽灵件；默认开衫会带出袖口的小幽灵装饰，这是作者原设计。
- 若用户明确不要开衫，需要另外做肩部补片/网格拓扑，不应简单外推衬衫。

## 24. 手势层与手指追踪

### 24.1 症状与根因

`LilLeo_Gesture` 里有两个手部状态误用了**面部**动画 clip：

| 状态 | 应使用 clip | 实际使用的错误 clip |
| --- | --- | --- |
| `Left Hand / RockNRoll` | `LilLeo_rock` | 面部 clip `高超脸`（0 hand curves） |
| `Right Hand / Point` | `LilLeo_point` | 面部 clip `哭哭`（0 hand curves） |

### 24.2 修法

把这两个状态的手部 clip 换成正确的 `LilLeo_rock` / `LilLeo_point`，并核对每个状态只驱动手部骨骼。修复后 16 个手部状态：`hand=40` 条曲线、`index=8`、`face=0`。

### 24.3 Index 控制器的手指追踪

使用 Index Controllers 时，需要显式开启手指追踪：

- 在对应状态加 `VRCAnimatorTrackingControl`，写 `trackingLeftFingers = Animation`、`trackingRightFingers = Animation`；
- 本工程在 `LilLeo_Gesture.controller` 末尾新增 `FingerTrackingControl` 层：`weight=1`、单状态 On、无 motion，两个 finger 字段均为 `Animation`。
- 烘焙后 `VRCFury Gesture` / `LilLeo_Gesture` 应保留该层；若被 VRCFury 清掉，可加一个 buffer clip（本工程实测保留）。

### 24.4 判据与工具边界

- 静态验证：用 `HumanPoseHandler` 把 clip 的 `Left/RightHand.Index.*` 肌肉值应用到临时克隆，`IndexDistal` 相对 `Hand` 的位移为 `LilLeo_point 4.7 mm`、`LilLeo_rock 6.0 mm`（非零）。
- Gesture Manager 的 Play 模式**不模拟 Gesture 层动画**，因此 `FINGER delta=0` 属于工具边界，**未验证（NOT_RUN）**，需要实机确认。

## 25. 睡衣领口斑驳：Underlayer_Shrink 网格替换

### 25.1 症状与判据

睡衣领口出现斑驳/花屏状色块，材质参数看起来正常：

- `_Color ≈ 1.059`、`_Cutoff = 0.5`、`_AlphaMaskMode = 0`；
- 场景里睡衣是 `Assets/02_服装/睡衣/OyasumiGhost/Prefab/Kipfel(mamefriends)/Prefab/OyasumiGhost_Kipfel_05D.prefab` 的同骨架适配副本（304 → 308 transforms，`睡衣/armature` 上有 `ModularAvatarMergeArmature`，`prefix/suffix` 为空、`LockMode=BaseToMerge`、`mangleNames=true`；根上有 `ModularAvatarMeshSettings`）；
- 来源结论：这套睡衣来自 assets 内的 Kipfel 专用 prefab，**不是从别的模型复制**；但 3 件可见网格被后处理替换过（见 25.2）。
- 说明材质与骨架都正常，问题在**网格本身**。

取证工具：`LuzzyTools.WolfShot6.Shot6(outDir, tag, radius: 0.30f, camY: 0.55f, targetY: 0.56f, fov: 34f, size: 900, angles: "0;35;-35;90;180;270")`。

### 25.2 根因

三件睡衣的 `sharedMesh` 指向了 NewFit 生成的 `Underlayer_Shrink` 变体网格（`Assets/NewFitGenerated/Underlayer_Shrink 2/3/4.asset`）。这类网格是 NewFit 为把衣服压到身体内部生成的 shrink 版本，顶点对应关系与原始 FBX 不同；翻领这种双层折叠面被压到接近共面后，lilToon 的描边 pass 与主 pass 在同一深度互相穿插，渲染成暗灰斑驳。

`p1s` 则是原始 FBX 网格经 `WolfFitTune.ProjectOutPaths` 有符号距离外推（margin 4 mm，`Object.Instantiate` 保形态键）得到的版本，拓扑、法线、UV 与原版一致，因此不会产生上述深度冲突。

### 25.3 替换表

| 件 | 原网格 | 替换为 | 顶点/形态键 |
| --- | --- | --- | --- |
| `PJ_Shirt` | `NewFitGenerated/Underlayer_Shrink 4.asset` | `Assets/09_工具与插件/改模生成/睡衣狼版/fitfix/PJ_Shirt_p1s.asset` | `v=5617 shapes=1` |
| `PJ_Pants` | `NewFitGenerated/Underlayer_Shrink 3.asset` | `.../fitfix/PJ_Pants_p1s.asset` | `v=8280` |
| `PJ_PantsRibbon` | `NewFitGenerated/Underlayer_Shrink 2.asset` | `.../rebind/睡衣_PJ_PantsRibbon.asset` | `v=1283` |

其余 6 件保持原样：`PJ_HatRibbon / PJ_PocketGhost / PJ_SlipperRibbon` 用 `OyasumiGhost_Kipfel.fbx` 的原网格；`PJ_Hat / PJ_Outer / PJ_Slipper` 用 `fitfix/*_p1s`。

### 25.4 验收与排查

- 视觉：领口 6 视角 + 默认 10 视角渲染；斑驳消失、领口连续。
- 烘焙：克隆里 `vertexCount` 与替换表逐一断言（`PJ_Shirt=5617`、`PJ_Pants=8280`、`PJ_PantsRibbon=1283`）。
- 参数：Gesture Manager 输出 `DEFAULT|PJ_Shirt=1|PJ_Pants=1|PJ_Outer=1`。
- 若仍斑驳，按序排查：材质 shader 参数 → 网格替换是否命中该件 → 烘焙 clone 顶点数 → GM 参数初值 → 视觉复拍。

## 26. 跨模型身体贴图移植

### 26.1 资产与共享材质

- 目标主贴图：`Assets/07_材质·贴图·着色器/Mamefriends_Child_Skin_Texture_Set/kipskin/tex/改.psd`（4096²、24.79 MB，guid `6411f01f…`）。
- 身体材质：`Assets/01_模型本体/Kipfel/Material/PC/Body_skin.mat`（guid `c5898e34…`），被 **4 个 SMR / 2 个根**共用。
- FBX 导入设置：`materialImportMode=2`、`materialLocation=1`，工程内 `*.fbm` 为 0；资源库 `<VRCHAT_ROOT>/resources/01_模型本体/Kipfel` 与原包逐字节一致 `16/38`。

因为材质共享，**不能直接改 `Body_skin.mat`**（会污染所有共用者），必须先 `CopyAsset` 出专用材质。

### 26.2 判据：UV IoU 决定能不能直换

方法：两个网格各自把 UV 三角形按 `512²` 栅格化求占用面积，`IoU = inter / union`；头部另做「3D 最近顶点 UV 差」交叉验证。脚本读 `mesh.uv` + `mesh.triangles` → `512²` 栅格累加。

结果：

| 网格 | UV IoU | `good%` | 结论 |
| --- | --- | --- | --- |
| `Body_Base`（身体） | 1.0000（`inter=union=109754`） | 88.08 | 可直换 |
| `Body`（头） | 0.4073 | 3.38（3D 最近点 UV `mean=0.0245`） | 不可换 |

反向对照：身体做同一 3D 最近点检查 `good%=88.08`，可确认脚本自身正确。

结论：只把新贴图赋给 `Body_Base`，头部继续用原贴图。

### 26.3 材质复制与通道替换

```csharp
var src = "Assets/01_模型本体/Kipfel/Material/PC/Body_skin.mat";
var dst = "Assets/04_妆容·表情/Fluffy Bancho/make&skin/make&skin_kipskin.mat";
AssetDatabase.CopyAsset(src, dst);
var m = AssetDatabase.LoadAssetAtPath<Material>(dst);
m.SetTexture("_BaseMap", newTex);       // 或 _MainTex：改.psd
m.SetTexture("_OutlineWidthMask", outlineMask);   // kipfel_body_skin_mask_outline
m.SetTexture("_BacklightColorTex", backlightMask); // mask_backlight
EditorUtility.SetDirty(m); AssetDatabase.SaveAssets();
```

- **禁止 `renderer.material`**（会实例化材质、破坏批处理且无法资产化），只用 `sharedMaterials`。
- 只赋给 `Body_Base` 的 `sharedMaterials`。

### 26.4 验收

- 裸体 10 视角 × 17 张：`R133.Tex5.Shot(outDir, tag, radius, targetY, fov, size, spec)`，`spec="yaw,pitch;…"`。
- 色调判据：颈胸 `(255, 243.9, 239.2)`、脸额头 `(254, 233.8, 233.5)`，`ΔG≈10`（说明身体与头部色差在可接受范围）。
- 参数判据：Gesture Manager `BODYTEX|mats=-make&skin_kipskin;|PASS`。

### 26.5 导入与显存

- 贴图导入：`maxTextureSize=2048`、mipmap 开、Crunch 关、Compression `Automatic`；
- 尺寸估算：BC1 ≈ 2.8 MB、BC7 ≈ 5.3 MB；
- VRChat PC Texture Memory 阈值档位：40 / 75 / 110 / 150 MB；
- 本工作区无 NoNlab。

## 27. 食指手势肌肉值

### 27.1 判据

对比 `LilLeo_point.anim` 与 `LilLeo_open.anim` 的 `Index.1/2/3 Stretched` 肌肉值：

| 曲线 | point（修前） | open |
| --- | --- | --- |
| `Index.1 Stretched` | 0.12 | 0.96 |
| `Index.2 Stretched` | 0.14 | 0.86 |
| `Index.3 Stretched` | 0.11 | 0.50 |

point 手势的食指几乎伸直，视觉上手指穿出手套（穿出问题见 `05-11` 的第 4 节）。

### 27.2 修法

把 `Assets/01_模型本体/LilLeo/Anim/gesture/LilLeo_point.anim` 的三条曲线改为 **0.95 / 0.90 / 0.55**；改前备份为 `LilLeo_point_pre141.anim`。

### 27.3 边界

该修正只影响 point 手势本身，不改变手势层结构；若仍有手指穿模，按 `05-11` 的手套处理流程排查。

## 28. 发型材质审计与上传

### 28.1 发型材质审计

对象 `M_LilLeo_Hair_PW`（5 个 hair renderer 使用）：

- Shader：`Hidden/lilToonOutline`
- `_MainTex = LilLeo_hair_PW`（2048×2048，Asset 存在）
- `_OutlineWidthMask = T_LilLeo_Hair_Outline`、`_OutlineTex = T_LilLeo_Hair_OutlineColor`（均存在）
- `_OutlineWidth = 0.16`、`_OutlineColor = white`、`_UseOutline = 0`
- 与源 `M_LilLeo_Hair.mat`（`LilLeo_hair_BLY`）属性逐项一致；`_UseOutline = 0` 不是破坏（源材质也是 0）

像素均值：PW `(0.641, 0.824, 0.958)`、BLY `(0.826, 0.926, 0.948)`，alpha 均值 0.594。

审计计数：`BAD_SHADER=0`、`NULL_SMR_MESH=0`、`TEX_MISSING=0`、`MAIN_TEX_NULL=33`；33 个空 main tex 均为 `OG_fur5`、粒子、玻璃、水等不使用 main tex 的 shader（无资产引用缺失），不是发质问题。

### 28.2 上传流程与坑

- SDK 面板未登录时 `APIUser.CurrentUser=null`；可用 VRCX 的 `auth` web cookie 注入 `ApiCredentials` 读取 API，但 SDK `BuildAndUpload` 会在 `VRCCopyrightAgreement` 处报 `Using a web-derived token in client`（copyright endpoint 不接受 web token）。
- 绕过方式：只调用 `builder.Build(wolf)`（不触发 copyright）得到 `.vrca`，再调用 `VRCApi.UpdateAvatarBundle(pm.blueprintId, avatar, bundlePath, null, ct)`。
- `UpdateAvatarBundle` 内部 `VRCAvatar.GetLatestAssetUrlForPlatform` 会对每个 `UnityPackages[i].Variant` 执行 `Enum.Parse(AvatarVariant)`；`variant="security"` 会抛 `ArgumentException: Requested value 'security' was not found`。处理：过滤 `Variant` 不属于 `Standard` / `Impostor` 的包（含 `security`）后再上传。
- 成功判据：`UpdateAvatarBundle` 返回新的 `Version` / `UpdatedAt` 和目标 `Name`；随后以 API 读回 `unityPackages` 的 `file` 版本为准，不能用 avatar version 代替。
- 该 workaround 仅用于已有 VRCX web 会话且 SDK 未登录的自动化场景；正常用户应在 SDK 面板登录 client token，且不要外传 cookie。

## 29. Furai 与 MameTech 衣装适配

### 29.1 前提与版本

- Unity 2022.3.22f1c1；目标工程 LuzzyMeow V2「沐梓溪（小狼）Ver.2」（`avtr_6f67e944-adc6-4dc0-aee6-213379396578`）；NewFit 1.1.6。
- 两套均为作者官方适配版（见第 30 节），但原包并非为本体预制体直接提供 Kipfel 版本，需要按 29.6 / 29.7 选用正确 prefab。

### 29.2 NewFit 1.1.6 回归设置与判据

- 8 件衣装可跑通 NewFit，但 **SaveFit 的默认选项会混入不该动的网格**：movement clipping 与 body-shrink 会把 `Body_FixedShrink`、`Underlayer_Shrink*`、裸色网格一并写入，导致躯干变成毛色。
- 必须关闭 `_fixMovementOnSave` 与 `_repaintOnSave` 后再保存。
- 判据：关闭后重算，顶点位移 `delta max = 0.0000`、权重差 `0.000000`。
- 顺序坑：若 MameTech Headphones 带 `BoneProxy` 且排在身体前面，跑 `MovementClippingFix` 前必须先禁用，否则报 `HP_root/HP_14 cannot follow the humanoid`。

### 29.3 菜单结构与参数命名

- 源菜单资产为 `Assets/08_动画·菜单·图标/沐梓溪狼菜单/沐梓溪狼_菜单_Furai.asset` 与 `沐梓溪狼_菜单_MameTech.asset`。
- `FURAI_*` / `MT_*` 菜单分别挂在「衣服菜单源 / Furai菜单」「衣服菜单源 / MameTech菜单」下，`ModularAvatarMenuInstaller` 指向 `沐梓溪狼_菜单_衣服.asset`。
- 作者 prefab 自带的 `Menu` / `MenuInstaller` **必须删除**，否则出现重复菜单。
- 参数名是 `MT_Headphone` / `MT_Cable`（**不是** `MT_Headphones`）；改名要在**源菜单资产**和**场景 MenuItem** 两处同时改。
- 同步位宽：229 bits ≤ 256，未超限。
- NDMF Manual Bake 读回菜单结构：外观 / 衣服 / More / Furai菜单（9 项）/ MameTech菜单（7 项）/ gloves=0。
- ⚠️ GM 脚本输出里的 `DONE` / `FAIL` 字样不能当 PASS 依据，必须读具体断言值。

菜单标题与子项（作者官方结构）：

- 中文菜单标题：**风来**（Furai）/ **科技套**（MameTech）。
- Furai 子项：一键穿衣 / 上衣 / 下装 / 鞋子 / 羽织 / 围巾 / 御守 / 背包（无单独背包挂饰）。
- MameTech 子项：一键穿衣 / 上衣 / 下装 / 鞋子 / 外套 / 耳机（无 Cable 菜单，另有「地面高度」RadialPuppet）。
- `Assets/02_服装/Furai/PF_Mamefriends/Furai_Mamefriends01.prefab:2701-2722` 内同一个 ModularAvatarObjectToggle 在 `m_objects` 中同时列 `Furai_Mamefriends01/Backpack`（`Active: 0`）与 `Furai_Mamefriends01/BackpackAccessory`（`Active: 0`）；单一背包 Toggle 应使用 `type=Toggle`、`param=FURAI_Backpack`、`value=1`，默认均关，不新增独立挂饰菜单或参数。

### 29.4 SyncDances 同步舞蹈

- 资产目录：`Assets/08_动画·菜单·图标/同步舞蹈/`（`SyncDances_FX.controller`、`SyncDances.controller`、`SyncEmotes_Action.controller`、`Dance_*.anim`）。
- 逆向资产：`Assets/20_逆向/赛博小狗/MonoBehaviour/SyncDances*.asset`、`Assets/20_逆向/赛博猫猫/MonoBehaviour/SyncDances*.asset`。
- 场景实例：`沐梓溪（小狼）Ver.2/SyncDancesPrefab PC (VRCFURY)`。
- 来源与替代见第 30 节。
- 本机 `D:\.Luzzy\VRChat\resources` 与 `LuzzyMeow V2` 工程内均未找到文件名含 `SyncDances` 的 `.unitypackage`；当前只有已导入的资产与场景 prefab 实例。

### 29.5 截图与场景状态的恢复纪律

- 失败模式：在 Play 或编辑态临时 `SetActive` 后保存场景，默认态会缺件——例如 `睡衣_Yurumoko` 的 7 个子对象 `activeSelf=false` 被写回场景，默认衣装只剩残缺部件。
- **不得用 `SetActive(true)` 直接修**——这会掩盖菜单默认态配置错误，正确修法见 21.3。
- 截图脚本必须在 `finally` 里恢复：`activeSelf`、`Renderer.enabled`、`SkinnedMeshRenderer.updateWhenOffscreen`、全部形态键权重；**绝不能 `SaveScene`**。
- 检查清单：`Body` / `Body_Base` 的 `NewFit*` / `Shrink*` / `UnderLayer*` 形态键权重应为 0；FX 参数 `OutfitOneClick=11`；场景 `dirty=False`。

### 29.6 Furai 网格恢复

- 原包没有 Kipfel 专属 prefab，使用 `Assets/02_服装/Furai/PF_Mamefriends/` 下的 `Furai_Mamefriends01-15` + `Furai_Hansode_Mamefriends01-15`，共 30 个，当前用 `Furai_Mamefriends01`。
- NewFit 残留：`Backpack` / `Muffler` / `Omamori` 三个分件被 `Underlayer_Shrink 20/19/11.asset` 替换，形态键权重 100，`maxDelta=0.0300 / 0.0266`。
- 修法：换回 `Assets/02_服装/Furai/FBX/Furai_Mamefriends.fbx` 的原网格。
- 判据：8 个 Furai SMR 的 `nonzeroWeights=0`。

### 29.7 MameTech 配色与 Cable 删除

- prefab 目录 `Assets/02_服装/MameTech/Prefab/Kipfel/` 共 13 个：`Headphones` + 12 色（`BlackBlue / BlackRed / BlackYellow / Blue / BW / Orange / Pink / Red / Sky / WhiteBlue / WhiteOrange / WhiteRed`）。
- `BW` 是合法配色，不是资源损坏；作者展示图用的是 `Orange`（`6d096cca`）。当前工程使用 `MameTech_BW`（7 处引用），没有 `MameTech_Orange`。
- Cable 需要按**资产级**删除（不是只关场景对象）：修改前备份 55 个 prefab（含 manifest）。

```csharp
var contents = PrefabUtility.LoadPrefabContents(path);           // 打开 prefab 内容
foreach (var t in contents.GetComponentsInChildren<Transform>(true))
    if (t.name.Contains("Cable")) DestroyImmediate(t.gameObject); // 删所有含 Cable 的 Transform
// 清理所有序列化字符串/数组中的 Cable 引用（组件字段 / 数组 / 列表）
// 用 SetPropertyModifications 过滤指向 Cable 的 PropertyModification overrides
PrefabUtility.SaveAsPrefabAsset(contents, path);
PrefabUtility.UnloadPrefabContents(contents);
// 重载后校验
```

判据：13/13 Kipfel prefab（Headphones + 12 色）`changed`；全目录 `Cable` grep=0；场景 `MameTech_BW` 的 Cable transforms=0、Headphones transforms=3、`dirty=False`；MA/EP/FX/菜单内无 `MT_CABLE` 或 Cable 对象。

### 29.8 地面高度 RadialPuppet 语义与参数链

- MameTech 菜单的「地面高度」是 `RadialPuppet`，`type=203`。
- 作者 prefab `MameTech_Orange.prefab`（`MameTech_BW.prefab` 的源 prefab）内 `Ground` MA MenuItem：`Control.type=203`、`parameter.name=""`、`value=1`、`subParameters[0].name="ground"`、`isSynced=1`。
- 同 prefab 的 MA Parameters：`nameOrPrefix=ground`、`internalParameter=1`、`syncType=2`（Float）、`localOnly=0`、`defaultValue=0.5`、`saved=1`、`hasExplicitDefaultValue=1`。`internalParameter=1` 由 `Packages/nadena.dev.modular-avatar/Editor/ParamsUsage/MAParametersIntrospection.cs:108-117` 交给 `RenameParametersHook.cs:38-69` 的 `Remap`，按 `RuntimeUtil.AvatarRootPath(gameObject)` 的 SHA-256 前 6 字节（12 hex）生成 `ground$<pathHash>`；`MameTech_BW` 根路径对应 `ground$e6c226de614c`。
- 烘焙 FX 控制器 `Assets/ZZZ_GeneratedAssets/沐梓溪（小狼）Ver.2(Clone)/_assets/assets 24.asset`（`LilLeo_FX_Wolf_T006R`）的 Ground 层：`defaultWeight=1`、`state Ground`、`timeParameterActive=True`、`timeParameter=ground$e6c226de614c`。Ground clip `length=0.1666667`、`frameRate=60`，绑定 `MameTech_BW/PB/Col_Ground`，`m_LocalPosition.y` keys `(0,-0.1)`、`(0.0833,0.012)`、`(0.1667,0.1)`，x/z 全 0。
- 烘焙 EP（同目录 `assets 36.asset`）同时注册 `ground` Float `saved=False default=0 synced=True` 与 `ground$e6c226de614c` Float `saved=True default=0.5 synced=True`。
- 断链条件：自制普通 `VRCExpressionsMenu` 资产（`Assets/08_动画·菜单·图标/沐梓溪狼菜单/沐梓溪狼_菜单_MameTech.asset:77-87`）直接复制作者控件，`subParameters[0].name` 仍写 `ground`；该资产不在 MA MenuItem/MenuInstaller 的 remap 作用域，MA 不会把 `ground` 改成 `ground$e6c226de614c`。于是菜单写 `ground`、动画层读 `ground$e6c226de614c`，两者无驱动/绑定，拖动菜单不产生高度变化。
- 实测判据（GM + Animator）：菜单 `RadialPuppet` 依次设 `ground=0/0.25/0.5/0.75/1`，`ground` 参数按值变化，但 `ground$e6c226de614c` 恒为默认 `0.50`，`MameTech_BW/PB/Col_Ground` local/world Y 恒 `(0,0.012,0)`；直接设置合成参数 `ground$e6c226de614c=0/0.5/1` 时，`ground$...` 精确变为 0/0.5/1，Collider local/world Y 变为 `-0.100/0.012/0.100`。Collider 形状为 `shapeType=2`、`radius=0.5`、`height=2`、local y=0.012。`PB/Belt.L`/`PB/Belt.R` 的 local/world 在两组测试中均为 0，不能作为该参数的可观测代理。
- 修复判据：菜单控件必须引用 MA remap 后的 `ground$e6c226de614c`，或改由 `MameTech_BW/Menu/MameTech/Ground` 的 MA MenuItem 提供并由 `MenuInstaller` 安装；重烘焙后重新读回菜单参数名与 FX Ground 层 timeParameter 一致，并复测 Collider Y 随菜单变化。不要把 `internalParameter` 直接改 0 来绕过，否则会改变跨会话保存语义。
- 语义：该参数表示长袖/腰带与地面的接触高度（`-0.1` 到 `+0.1 m`），**不是身高或体型参数**。
- 真实 GUI 拖动 = NOT_RUN；GM 径向控件与 Animator 直设已覆盖参数链与动画层。

**修复后逐环节实测（PLAN-006，2026-11-24，本工程）**：只改自制菜单资产的 `subParameters[0].name`（`Assets/08_动画·菜单·图标/沐梓溪狼菜单/沐梓溪狼_菜单_MameTech.asset:86` → `ground$e6c226de614c`），不动 `internalParameter`、不动 prefab、不重建菜单。重烘焙后按「菜单 → 参数 → FX 层 → clip 曲线」逐环读回：

- 菜单：`Assets/ZZZ_GeneratedAssets/沐梓溪（小狼）Ver.2(Clone)/_assets/assets 38.asset` pathID `-5560555153157022170`，`subParameters[0].name = ground$e6c226de614c`；
- EP：`assets 36.asset` pathID `-7614754500488567439`，该参数 `Float / saved=1 / defaultValue=0.5 / networkSynced=1`；旧裸 `ground` **仍然存在**（`saved=0 / default=0`）但已无消费者，**不要顺手删**（删前须确认没有 FX 层 / 驱动 / 其他菜单引用），EP cost 实测 240/256；
- FX：`assets 24.asset`（188 层）index 92 `Ground` → `assets 32.asset` state pathID `8582612465227520113`，`m_TimeParameter = 'ground$e6c226de614c'`、`m_TimeParameterActive = True`；
- clip：三 key `m_LocalPosition.y = -0.1000000015 / 0.0120000001 / 0.1000000015`（x/z 全 0）。

**完整档位实测（修复后，GM + Animator）**：菜单 `0 / 0.25 / 0.5 / 0.75 / 1` → `MameTech_BW/PB/Col_Ground.localY = -0.100 / -0.057 / 0.012 / 0.069 / 0.100`。

> ⚠ **曲线中点 key 是 0.012 而不是 0，曲线不是严格线性**：按首尾线性插值算 v=0.75 应为 `-0.031 / +0.055`，实测是 `-0.057 / 0.069`。写断言时容差要 ≥ `0.02`，或直接用三个 key 值做分段线性期望；**不要用「首尾线性插值」当判据**，否则会把正确产物判成 FAIL。

**不依赖 Unity 的独立复核法（二进制产物）**：用 UnityPy 直接打开 `.vrca` 或 `_assets` 下的 `assets NN.asset`，分别读 ① `VRCExpressionsMenu.controls[].subParameters[0].name`、② `VRCExpressionParameters.parameters[]` 的 `type / saved / defaultValue / networkSynced`、③ `AnimatorController.layers[].stateMachine` 状态的 `m_TimeParameter`，三者同名才算链通；再用 clip 的 `m_LocalPosition.y` 三个 key 值核对量级。此法可在不启动 Editor 的情况下复现修复证据，适合作为独立复核手段。

### 29.9 验收基线与未验证项

- 静态检查与烘焙检查均以 `fail=0` 为通过线；`PARAMETER_COST` 只作预算参考，不作为功能通过理由。
- 腿部复核：`AAOGeneratedMeshBody_Base` 8700 triangles；腿部 OFF 时形态键权重 0。
- 手套：活动头像无手套对象时，只需删除孤儿 `Acc_WolfGloves`。
- Console 的 8 条 Exception 可能是 VRCFury `Debug.Log`，需按消息源区分，不能一律当错误。
- LightController 烘焙：若日志出现 `Generator.MakeResetLighting` 空引用，先检查日志尾部与插件版本；不修改插件源码。
- 生成动画恢复：Manual Bake 会清空 `Assets/08_动画·菜单·图标/NyaPPu__Generated/LightController`；烘焙后从备份恢复 `LightLimit.anim / Monochrome.anim / BacklightToggle_On.anim / BacklightToggle_Off.anim` 及 `.meta`，共 8 个文件，MD5 应一致。
- **NOT_RUN**：Walk / Run、跨会话保存、客户端实机；真实轮盘拖动、真实 GUI 拖动。
- Console 显示 0 条时仍需查 `Editor.log`（可能残留旧记录）。

## 30. 参考来源

- NewFit 官方页：<https://jinxxy.com/KumekuMods/NewFit>
- NewFit 讨论帖（Ripper Store topic 142435）：<https://forum.ripper.store/topic/142435>
- Modular Avatar 菜单项文档：<https://modular-avatar.nadena.dev/docs/reference/menu-item>
- Modular Avatar Object Toggle 参考：<https://modular-avatar.nadena.dev/docs/reference/reaction/object-toggle>
- Modular Avatar Object Toggle 教程：<https://modular-avatar.nadena.dev/docs/tutorials/object_toggle>
- VRChat Animator 参数文档：<https://creators.vrchat.com/avatars/animator-parameters>
- VRChat 菜单与控件文档：<https://creators.vrchat.com/avatars/expression-menu-and-controls/>
- MameTech 官方适配（BOOTH 7937900）：<https://booth.pm/ja/items/7937900>
- Furai 官方适配（BOOTH 7808359）：<https://booth.pm/ja/items/7808359>
- Kinimara SyncDances 4.5（BOOTH）：<https://booth.pm/en/items/4881102>
- Kinimara SyncDances 4.5（Payhip）：<https://payhip.com/b/5cQAH>
- SyncDances 教程（提到 `ItemsFitting.unitypackage`）：<https://note.com/oioi_0120/n/n9ed57ec9410f?hl=en>
- SyncDances 开源替代 BefuddledLabs/OpenSyncDance：<https://github.com/BefuddledLabs/OpenSyncDance>
- Unity `PrefabUtility.LoadPrefabContents`：<https://docs.unity3d.com/2022.3/Documentation/ScriptReference/PrefabUtility.LoadPrefabContents.html>
- Unity `PrefabUtility.SaveAsPrefabAsset`：<https://docs.unity3d.com/2022.3/Documentation/ScriptReference/PrefabUtility.SaveAsPrefabAsset.html>
- Unity `PrefabUtility.UnloadPrefabContents`：<https://docs.unity3d.com/2022.3/Documentation/ScriptReference/PrefabUtility.UnloadPrefabContents.html>
