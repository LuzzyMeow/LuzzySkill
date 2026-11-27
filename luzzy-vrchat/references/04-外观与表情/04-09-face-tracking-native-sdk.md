# 原生 Face Tracking（SDK 3.10.6+）：配置、映射与修复

用 VRChat Avatars SDK 3.10.6+ 的原生 Face Tracking（客户端直接驱动 blendshape，"outside the animator"）接面捕，或排查原生面捕「映射了却不动 / 眼动被覆盖 / 高光漂移」时读本文档。

> 适用范围：LuzzyMeow V2 沐梓溪狼；Unity 2022.3.22f1c1 / SDK 3.10.6 / MA 1.18.7 / NDMF 1.14.8 / AAO 1.9.21 / VRCFury 1.1442.0 / lilToon 2.4.1。OSC/VRCFT 动画层方案见 [04-08](04-08-face-tracking-osc-and-repair.md)；早期调研见 [04-04](04-04-native-face-tracking-two-heads.md)。
> 官方文档：<https://creators.vrchat.com/avatars/face-tracking/>、<https://creators.vrchat.com/avatars/face-tracking/osc>。

## 1. 版本前提与升级

- **SDK 3.8.2（2025-06-25）没有原生 FT**：Descriptor 序列化属性只有 `lipSync`/`VisemeSkinnedMesh`/`enableEyeLook`；全程序集扫描无 `*FaceTracking*` 类型。原生 FT 自 **Avatars SDK Beta（开发者更新 2026-09-24）** 起提供。3.8.2 上继续用 VRCFT + FX 方案；要原生 FT 须单独评估升级，别顺手升。
- **SDK 3.10.6 升级必须成对**：VRCFury ≥1.1442.0（否则 `CS0618 TypeCost obsolete` 编译中断）、AAO ≥1.9.21、MA ≥1.18.x、NDMF ≥1.14.x。升级流程与 VPM 镜像取包见 [01-01 §10–§11](../01-环境与工具链/01-01-environment-and-toolchain.md)。
- 升级后**必须重跑一次 Manual Bake 并逐项比对**（EP n/bits、菜单项数量、`MA Responsive` 层数；本例 EP 175/216 不变、兜帽卫衣 6 项不变、4 个联动层不变），再上传。

## 2. Descriptor 字段与最小配置

3.10.6 新增 Face Tracking 区块，字段全在 `VRCAvatarDescriptor` 上（反射实测）：

| 字段 | 类型/语义 |
|---|---|
| `enableFaceTracking` | bool 总开关 |
| `useAllTrackingKeys` | bool 使用全部追踪键 |
| `faceTrackingMeshes` | `List<SkinnedMeshRenderer>` 目标网格 |
| `faceTrackingBlendshapesSetList` | `List<FaceTrackingBlendshapesSet>` 映射集 |
| `faceTrackingParameterBehaviors` | 追踪键 → animator 参数转发（门控用） |

关键枚举：`FaceTrackingKey`（**103 项**，末项 Max）、`EyelidType.FaceTracking=3`、`CustomEyeLookSettings.EyeGazeMode.Both=2`、`LipSyncStyle.VisemeBlendShapeFaceTracking=5`。

**最小可用配置**：

```text
enableFaceTracking = true
useAllTrackingKeys = true
faceTrackingMeshes = [Body]
faceTrackingBlendshapesSetList = [set]
customEyeLookSettings.eyeGazeMode = Both
eyelidType = FaceTracking
lipSync = VisemeBlendShapeFaceTracking   ← 只有这一项才有 Viseme Dampen
```

## 3. BlendshapesSet 映射

### 3.1 按枚举索引的字符串数组（不是字典）

`FaceTrackingBlendshapesSet.faceTrackingBlendshapeNames` 是**按 `FaceTrackingKey` 枚举索引**的字符串数组（**长度必须 = 103**），不是「键名→blendshape」字典。配好 set 后仍有 38 个追踪键不生效，就是没按索引填。

**填法**：逐索引 `Enum.ToObject(keyType,i).ToString()` 与 mesh 键名比对——精确同名优先 → 别名表 → 仍无则留空字符串。本例 **exact 39 + alias 26 = 65/103**，viseme 15/15。

**别名表**（本模型实测）：

```text
BrowLowerer        → BrowDown
LipFunnelUpper/Lower → LipFunnel
LipPucker*         → LipPucker
MouthLowerDown*    → MouthLowerDown
MouthCornerPull/Dimple/Slant → MouthSmile*
NoseSneer*         → NoseSneer
CheekSuck*         → CheekSuck
MouthUpperDeepen*  → MouthUpperUp*
```

### 3.2 拆分 Set：长度不变 + 空名占位 + 乘数 0

拆分实现是**长度不变 + 非保留索引置空名 + 乘数 0**；空名不是有效 blendshape，不参与写入。

- 读回 4 集均 n=103，但只有对应区间有真实名+乘数 1；空名槽乘数=0。
- **判断拆分是否有效看非空名与乘数，不能看数组 Length**；空名占位是合法做法。工具：`Assets/Editor/PLAN002FTNativeBuild.cs CloneSetBlank`。

### 3.3 Auto-Fill 补不出自定义键

`FaceTrackingAutoFill.cs:56-64` 的别名表**不含 `eye_look_*`**；按「精确同名优先」自动填充只填 ARKit 名。凡自定义键（如 `eye_look_L/R`、`FT_eye_look_*`）**必须手动登记**。

## 4. Gaze 通道语义

官方口径（核对 <https://creators.vrchat.com/avatars/face-tracking/osc>）：

- gaze 是 **8 个单极性 0..1 方向通道**（`/tracking/face/v1` 102 字节 blob，索引 0–7 = 右眼 Out/In/Up/Down + 左眼 Out/In/Up/Down），**不支持 signed**。
- **「several Tracking Keys can share the same blendshape」且「highest value wins，不叠加」** → 4 个水平键两两映射到 `eye_look_L/R` 合法。
- multiplier 源码 `Mathf.Clamp(value,0f,10f)`（`FaceTrackingBlendshapesSetDrawer.cs:532`）——**不能为负**；反向只能靠「映射到不同键」，不能靠负 multiplier。
- 映射表必须手动改；改完做一次方向 A/B：**`eye_look_L` 实测使瞳孔向画面右偏，键名与实际方向相反**（以实测为准）。

## 5. EyeGazeMode 三态与 SDK 预览 bug

- `EyeGazeMode=Both` 以为骨骼旋转能补偿水平位移——**补不了**：骨骼 `Eye.L/Eye.R` 存在且各有 548 顶点全权重，但 `eyesLookingLeft/Right` 预设只差 **±2°**（Euler 178°↔182°），`Up` 与 `Straight` 几乎相同 → 4 态截图无可辨差异。要么重校准骨骼预设，要么改 `FaceTracking`（仅形变键）；别指望 Both 自动兜底。官方源码 `VRCAvatarDescriptorEditor3EyeLook.cs:132-142` 逐字说明三态。
- **`FaceTracking` 模式有 SDK Preview-only bug**（官方 issue tracked）：Unity 内预览只用骨旋转；`Both` 下 FT blendshapes 正常。反馈看板：<https://feedback.vrchat.com/open-beta/p/eye-gaze-mode-set-to-face-tracking-still-uses-bone-rotations-only-in-the-sdk-pre>。
- **不赌写入顺序，保持 `Both`**：官方文档只说 "VRChat handles tracking and blendshape updates outside the animator"，**没有** before/after、priority、override 规则（逐段核对）。用零顺序依赖方案（第 7 节新建专用键）绕过；别改成 `FaceTracking`，否则 Unity 内验证会被预览 bug 污染。

## 6. 几何幅度判别（瞳孔质心法）

**症状**：原生 FT 已启用、参数齐全、上游数据在流，但**瞳孔只不随视线左右移动**；上下、眨眼、嘴追全部正常（OSC 架构下同症）。

**根因**：**终点几何幅度不对称**，不是数据问题：

- ARKit 水平键 `EyeLookIn*` 近乎空键、`EyeLookOut*` 主要沿 **Z 轴前后推眼球**（ΔZ 绝对值 0.00109 > ΔX 0.00074）；
- 垂直键是干净的 ΔY≈0.0041（4–6 倍）；眨眼 maxDisp=0.0255、JawOpen=0.013（一个数量级）；
- 模型原生 `eye_look_L/R` avgΔX=∓0.0041~0.0048（比 ARKit 水平键大 12 倍）。

**判别配方（单键 @100 + 黑色瞳孔质心）**：12 键面部特写，量瞳孔质心位移：

| 键 | Δcx / Δcy |
|---|---|
| `EyeLookInLeft/Right` | 0.32 / 0.28 px（几乎不动） |
| `EyeLookOut*` | 5.0 / 5.12 px |
| `EyeLookUp*` | Δcy = −18 px |
| `EyeLookDown*` | Δcy = +42 px |
| 原生 `eye_look_L/R` | **Δcx = +36.68 / −41.53 px** |

**规则**：不要再去查参数/控制器/AAO；先跑矩阵把「哪一环失效」定量到键本身。**不换模型**——症结是「ARKit 水平键几何幅度 + 映射终点」，换模型会重演（两次同症均以 `eye_look_*` 为解）。

**OSC 架构下的对应修法**：眼动 clip 追加模型原生键（新建 Neutral/In/Out/Up/Down 5 clip 各写 `eye_look_L/R/UP/DW` 4 条，对应方向 100 其余 0）；**只在左眼子树写原生键**，右眼子树保留 ARKit，避免两眼权重叠加到 200（`WOLF_Eye_Look_*.anim`）。

## 7. Animator 覆盖与 FT 专用键（零顺序依赖）

### 7.1 第二条独立根因：常驻默认态层每帧写 0

**症状**：映射表把 gaze 水平键改到 `eye_look_L/R` 后，Unity Play 里手动设 100 会被刷回 0；而「上下、眨眼、嘴正常」。

**根因**：`[VF53] Defaults`（VRCFury FixWriteDefaults，1307 曲线）与 `FaceDefault`（w=1 Override，`LilLeo_face_zeroshape`，193 曲线）两个常驻层每帧写 `eye_look_L/R=0`；但这两层默认态 clip 里 `EyeClosedLeft/Right`、`JawOpen`、`EyeLookUp/DownLeft` **全部 absent** → 对照组不受影响。

**定位法**：Play 中挂最终运行时 `VRCFury FX`（127 层），设 `eye_look_L=100` → 数帧后读回 0；立即 set 77 能读到 → setter 正常，是 Animator 覆盖。**扫「常驻默认态层写了哪些 blendshape」，用「用户说正常的通道」做对照组**，一次定位覆盖源。

### 7.2 新建 FT 专用键 = 唯一零顺序依赖解法

Animator 曲线按属性名绑定，新名字不在任何既有 clip 里 → 无论 FT 先写还是后写都不被覆盖：

1. `Instantiate(Body.sharedMesh)` → `AddBlendShapeFrame` 复制 `eye_look_L/R` 的 `GetBlendShapeFrameVertices` delta → 存 `.asset` → 替换 `sharedMesh` → FT 映射指向新名（`FT_eye_look_L/R`）。
2. **从本模型自身 FBX 复制顶点增量**（不从无关模型复制）；原 347 键与顺序保持不变。
3. 校验：`maxDeltaDiff=0.000E+000`；场景/烘焙 FX 里 `FT_eye_look*` 曲线数 **0**；骨骼 125 / 材质 3 / 子网格 3 / 权重漂移 0。
4. 产物：`Assets/08_动画·菜单·图标/FT_v2/Mesh/Body_FTGaze.asset`（349 键，idx347/348）。

### 7.3 AAO 之后必须读回 + bones 骤减先打印名字

- **凡新增形变键，必须在 AAO 之后的烘焙产物里读回一次**（只验证场景不够）：`AAOGeneratedMeshBody shapes=349`、`FT_eye_look_L/R` idx347/348、`AAO_Merged=0`、delta −0.004136/+0.004842 未变；`optimizeBlendShape=False`、`mergeSkinnedMesh=False`、`removeUnusedObjects=False`。
- 烘焙产物 Body 的 `bones` 从 125 变 3 **不是眼骨丢失**：AAO 移除该 SMR 未使用的骨骼，保留的正好是 `Head`/`Eye.L`/`Eye.R`；材质 `make&skin`/`M_LilLeo_Body_Eye`/`M_LilLeo_Hair_PW` 齐全，十视角渲染无破面。**看到 bones 骤减先打印名字再判断**。
- AAO Inspector 弹「检测到未知的组件类型 `VF.Model.VRCFury` / `VF.Component.VRCFuryHapticSocket`」是共存提示：`Editor.log` 里是 `[NDMF] Error Reported:` 通道标签，正文明确「（不会影响原始 Avatar）」；不是 `error CS`、非构建失败。可在 `Tools/Avatar Optimizer/Optimization Metrics` 关闭该日志。判据看烘焙产物读回 + API 版本（本例 v100、349 键、103 项映射完整）。

## 8. 眯眼高光漂移（hightlight_* 共用顶点）

> 实施边界：本节记录的「129 点全部归零」会在眯眼时令前移的虹膜遮住静止高光，**新实施不得照搬该步骤**，见第 14 节的 88 个真实高光点与 4 个误伤虹膜点分类修补；本节未完成动态验证的部分仍按原样保留。

**症状**：只在开启面捕时出现；眯眼/眨眼时瞳孔里的高光跟着眼睑走，和 gaze 不同步，能溢出眼球轮廓。

**根因（定量判据，不是猜材质）**：LilLeo 狼头 Body_FTGaze 网格的「眼睛高光」不是独立 mesh、不是 UV 偏移、也不是 MatCap/Emission 材质动画，而是 **9 个作者笔误拼写的 `hightlight_*` blendshape**（多一个 t：`hightlight_A_up/down/small/big/circle`、`hightlight_B_up/down/small/big`，idx 79–87）。这 9 个键的 **129 个顶点（含法线/切线 delta 并集）与瞳孔/眼睑共用同一批顶点**。原生 FT 的 103 项 Set 不直接写 hightlight_*，只写 `EyeClosedRight/Left`(idx 8/9) 与 `EyeSquintRight/Left`(14/15)，于是这些键顺带把共用顶点推走。

**实测数据**（`Mesh.GetBlendShapeFrameVertices`，高光顶点集 129）：

- EyeSquint 100/100 高光顶点被移动，avg=(0,+0.005811,+0.005507)；EyeClosed 100/100，avg=(0,−0.005811,−0.005507) —— **两键对高光的作用完全反向**；
- eye_blink 88/100（不对称），eye_sleep 0/100，EyeSquint+EyeClosed(275) 0/100；
- FT_eye_look_L/R、eye_look_L/R、EyeLookUp/Down 100/100 跟随（gaze 与高光同步，问题只出在眼睑/眯眼通道）；
- 眼材质 slot1 `M_LilLeo_Body_Eye` 有 `_UseMatCap:1`，但 MatCap 是法线/相机投影，不能越过网格轮廓，**只是放大因素，不是根因**。

**修法（与第 7 节「新建 FT 专用键」同构，已实施并读回）**：在 Body_FTGaze.asset（小狼专属、唯一消费者）上**追加 4 个键**：`FT_EyeClosed_R/L`、`FT_EyeSquint_R/L`，各复制 `EyeClosedRight/Left`(273/274)、`EyeSquintRight/Left`(277/278) 的 frame0 delta，**但对 129 个高光顶点的 dv/dn/dt 全部归零**；再把 `faceTrackingBlendshapesSetList[0].faceTrackingBlendshapeNames` 的 [8]/[9]/[14]/[15] 改指这 4 个新键。眼睑/眼球形变完整保留（nonHiMoved=876~980），高光不再被眼睑键带动（hiMoved=0/129），gaze 键仍带高光正常跟随。同时清掉静态残留 `EyeLookUpLeft=100`、`eye_sleep=10`（第 9 节）。

**判据**：

- 源网格 349→353 键、verts=5171 / subMesh=3 / bones=125、原 349 键名与顺序不变、GUID 不变；
- 4 新键 hiMoved=0/129 且 nonHiMoved>0；
- **AAO 之后**烘焙产物仍是 `AAOGeneratedMeshBody bs=353`、4 新键 idx 349–352 与 `hightlight_A_up` idx 79 全部保留、无 `AAO_Merged_*`（optimizeBlendShape=0）；
- 十视角 + GM 逐键（EyeClosedLeft=100 / EyeSquintLeft=100 / 组合键）视觉复核为**必需**，静态/构建证据不能替代（Play 卡住时按 NOT_RUN 记）。

**不要照抄**：`iPupilX`（本工程 349 键里 0 命中，属其它素体）；[00-07 troubleshooting](../00-基底/00-07-troubleshooting.md) 的「高光色斑」是方向光>0.8 的渲染伪影，不同症状；lilToon MatCap 屏蔽只在材质 A/B 判定成立时才做。

## 9. 静态残留与表情层覆盖

- 场景里 `EyeLookDownLeft/Right` 静态权重 100，默认态瞳孔偏下且没被动画层重置：Blendshape 默认权重是场景序列化值；若 FX 层没有任何 clip 写 `EyeLook*`，运行时不会覆盖它（实测 FX 全部 clip 的 `blendShape.EyeLook*` 绑定=0 条，单键 @100 Δcy=+41.58/+42.43 px）。**出包前清掉这类静态残留**。
- `eye_look_*` 反向有 **86 条**曲线（手势表情层 + `GestureMute_*`），原生 FT 输出会被表情 clip 覆盖，需门控（`FaceDefault / Left Hand / Right Hand / WolfFace TangSmile` 层；门控做法见 [04-08 §3.7](04-08-face-tracking-osc-and-repair.md)）。

## 10. OSC → 原生迁移的回归与防复发

- **迁移必删旧 FT 动画层**：两套系统都写同一批 blendshape 会「打架/抖动」。删掉 `FT_Merge` 上的 `ModularAvatarMergeAnimator`（**保留 MenuItem/Installer/Parameters，菜单不丢**）。判据：烘焙后 `legacy FT layers remaining=0`。
- **迁移回归案例**：旧 OSC 架构用 `WOLF_Eye_Look_*.anim` 在 clip 里追加 `eye_look_*` 曲线；迁到原生 FT 删 MergeAnimator 后那条链路随之消失；新 Set 按「精确同名优先」只填 ARKit 名，`eye_look_*` 命中数=0 → 升级 SDK 后水平眼动「又坏了」。
- **铁律：凡是从 OSC/VRCFury 面捕迁到原生 FT，必须把旧 clip 里用过的自定义键名重新登记进新映射表**，否则静默丢失。查 `faceTrackingBlendshapeNames` 中以 `eye_look` 开头的数量即可自检。

## 11. 消费者输入边界（GM 不能伪造面捕）

**症状**：用 GM 驱动动画参数 `FT/v2/EyeSquintLeft=1`，Body 上 EyeSquint/EyeClosed/FT_EyeSquint_L/R 权重仍全为 0，误以为「眯眼坏了」。

**根因**：描述符 BlendshapesSet 的映射输入是 **FaceTrackingKey（硬件面捕键）**，不是动画参数；`FT/v2/*` 是另一套 ForwardToAnimator 输出，二者不通。读回描述符：`FT_EyeSquint_R/L` 在 PLAN002/EyeBrow 集(weight=1, 索引14/15)与 Body 集(weight=0)；GM 无面捕输入 → 恒 0。

**规则**：视觉面捕（眯眼/眼追/嘴型）只能用**真实 OSC/VRCFT 输入**或 VRChat 客户端验证，不能用动画参数伪造通过；**GM 只验参数/菜单/门控链路**。证据：`Assets/Editor/PLAN002Gm.cs`、`.plan-mode/evidence/plan002_gm.txt`。

## 12. 面捕菜单

### 12.1 原生 FT 下旧菜单 Toggle 的降级

原生 FT 由客户端直接驱动 blendshape，avatar 菜单参数不参与；`VisemesEnable/EyeTrackingActive` 等只写参数无消费者（删 MergeAnimator 后烘焙 FX 内这些参数消费者=0）。两种选择：

1. 接受降级（菜单保留但无效，**交付说明里写清**）；
2. 用 `faceTrackingParameterBehaviors` 把追踪键转发到 animator 参数再做门控（**未实测**）。

**不要**再让旧 FT 层回来。

### 12.2 面捕菜单重定向四步（避免 FT Controls 自递归）

**症状**：`Face Tracking by Hash`（FT Off/FT On/FT Controls）挂在根菜单。

**根因**：`PLAN002_FT` 的 MenuInstaller `installTargetMenu=根`；而「功能>面捕」子菜单资产＝`Face Tracking Control - UE Blendshapes LilLeo.asset`，若直接把 SimpleFTControls 装进它会产生 FT Controls→自身递归。

**做法**：新建 `沐梓溪狼_菜单_功能_面捕.asset`；`FT_Merge` MenuItem `Control.subMenu` 与 `PLAN002_FT` `installTargetMenu` **同指新资产**。

**烘焙读回判据**：根>功能>面捕>{FT Off, FT On, FT Controls>{Visemes Enabled/Eye Tracking/Lip Tracking/Facial Expression Disabled/FTEffects}}，根无 FT 项。

## 13. effects 动画树与主链分工

直接合并作者整条 FT 控制器会与描述符原生 set **双驱动眼/口主链**：作者 `FTOnly_Wolf` 的 52 子 Direct 树把眼口主链与 effects 耳尾混在一起，整份合入必重复写。

**做法**：只取根 Direct 的 **child43-46（effects）**做动画树，眼口主链交给描述符。

**边界**：Smile/Angry 在本模型无对应 blendShape 属空操作，**不得宣称生效**。

## 14. 高光归零补丁引起的虹膜遮挡与按眼补偿

> 适用范围：LilLeo 狼头、5171 顶点 / 353 形态键的 Body_FTGaze、Unity 2022.3.22f1c1、SDK 3.10.6、MA 1.18.7、NDMF 1.14.8、AAO 1.9.21、lilToon 2.4.1；已有第 8 节的四个 FT 专用眼睑键。**下列索引是本模型指纹，不可直接套到其他网格。**

### 14.1 症状、复现与根因

用户客户端截图显示面捕时白色上下高光消失、虹膜/瞳孔仍在。Unity 相机把视线输入与相机角度分开后，`FT_EyeSquint_R/L=60` 稳定复现；中性态正常。只把临时眼材质 Cull 改 Off，高光仍消失，排除仅背面剔除。保持原材质、让高光随虹膜移动后，同状态高光恢复。

原因是第 8 节补丁把高光位置 delta 归零，但虹膜仍在移动。虹膜 139 顶点的主位移在 Squint100 时 Z 约 +0.0047955，60% 时 +0.0028773；高光固定，落到虹膜之后。Closed 的 Z 方向相反，不能统一加正 Z。虹膜近刚性平移，顶点位移相对逐分量中位向量最大偏差约 0.000102，**不是严格零差刚性**。

### 14.2 顶点集合必须分类

| 集合 | 本模型数量 | 处理 |
|---|---|---|
| 8 个 A/B 高光形态键（排除 circle）的真实高光岛 | 88，左右各 44（A23+B21） | 四个 FT 眼睑键内，按眼、按键用该眼虹膜岛的中位平移，保持原高光相对虹膜位置 |
| circle 额外集合中被旧补丁误伤的左虹膜点 | 4：4859、4861、4862、4863 | 恢复对应 legacy EyeClosedLeft/EyeSquintLeft 的原 dv/dn/dt |
| circle 其余额外点 | 37 | 保留旧 FT 数据，不套高光平移 |

九个 `hightlight_*` 键的**稀疏记录/位置法线切线并集是 129**，不是 129 个独立高光几何点。按位置 delta 阈值统计可能得到 100，且含瞳孔点，不能当白名单。应以 A/B 八键与实际三角形连通岛交叉核对，88 点成立后再处理 4 个误伤点；不得把 129 整体加 Z。

### 14.3 实施与验证

从源 mesh 克隆专用 `Assets/_Gen/WolfR520/Mesh/Body_FTHighlightFollow.asset`，保持 353 键名、顺序、帧权重，只替换小狼 Body 引用。源 mesh 和源材质不改。四个 FT 键：右侧各 44 点差异、左侧各 48 点差异；其余 349 键逐帧**位置**一致，基准顶点/UV0–7/拓扑/蒙皮/bindposes 一致。落盘与 `.vrca` 读回发现 19 个非目标键的 ≤2e-6 法线/切线微值被 Unity 序列化归零，最大误差 ≤2e-6，不能宣称全通道字节完全不变；须用 `LoadAssetAtPath` 和实际 bundle 复核并记录容差。4 个 circle 点是相对旧 FT 零值的有意行为变更，采用 legacy 数据，不是恢复旧 FT 原值；legacy 与 FT 同时驱动的叠加仍需客户端观察。

验证记录应包含：逐键逐帧差异、实际 NDMF 产物的 353 键及四个 Set 映射读回、`eye-shots/final_source_*` 15 种输入×7 种相机角度（105 图）。相机样本已判读：中性、上下左右及斜向注视、眯眼 25/60/100、注视叠加眯眼、睁大、闭眼 50/100；完全闭眼时高光被眼睑遮挡，没有穿透。眼部矩阵是**网格变形视觉实验**，不能冒充原生追踪输入运行。

GM 只验真实轮盘菜单事件、参数和门控；原生 FaceTrackingKey 的消费者在客户端，当前 GM 不实现该输入，遵守第 11 节。客户端最终效果仍须实机面捕与相机角度往返取证，不能从上述实验外推「客户端已修复」。

**组合边界（相机实测）**：把 legacy `EyeSquintRight/Left` 与 `FT_EyeSquint_R/L` 同时设 25/60/100 并拍 yaw 0/±35，100% 斜角可见高光浮出眼睑；正常只驱动 FT 专用键的矩阵未见该问题。4 个 circle 点采用 legacy 数据是有意行为变更，不是恢复旧 FT 零值。该组合不在已验收路径内，客户端若出现手势表情与面捕叠加需另行门控/复测，不得把正常 FT 矩阵 PASS 外推到组合。

### 14.4 来源与裁决

- 依据：第 8 节归零方案与第 11 节消费者边界，以及独立 YAML 稀疏 delta 解析与 Unity Mesh API 读回的交叉核对。
- [VRChat Face Tracking](https://creators.vrchat.com/avatars/face-tracking/)：原生映射在 Animator 之外更新、多个 Tracking Key 可共享 shape 且最高值优先；横向双槽映射未因无证推断而改写。
- [Unity 2022.3 BakeMesh](https://docs.unity3d.com/2022.3/Documentation/ScriptReference/SkinnedMeshRenderer.BakeMesh.html)：`unity_docs` 按 2022.3 成功读回实际蒙皮快照与 useScale 语义；Anysearch 网页 extract 该页失败，属抓取失败而非无资料，未用 6000.5 页面替代当前版本依据。快照 useScale=false 时按 Renderer.Transform 转世界坐标。
- Anysearch 通用故障搜索未找到该模型的直接案例，材质搜索返回无关条目；实施依据为官方机制、当前资产和可复现实测，不能写「联网查到了相同修复案例」。

## 15. 仅瞳孔非高光流星：第二发光滚动贴图 + 静态瞳孔遮罩

**问题**：想让狼眼瞳孔上有一道缓慢滚动的「流星/流光」发光，但**只覆盖瞳孔暗域**，不糊到白色高光、底部棕色反光、青色虹膜和眼睑；用户给的 PSD 三层图里**没有独立瞳孔遮罩**。本节记录从三层源图造遮罩与发光图、在 lilToon 第二发光通道叠加的可复用做法。**所有材质数值/坐标是本实例指纹，不可照抄到别的模型。**

**版本快照**：Unity 2022.3.22f1c1 / Avatars SDK 3.10.6 / MA 1.18.7 / NDMF 1.14.8 / GM 3.9.9 / lilToon 2.4.1。证据等级：源图与生成/读回为**像素级可复现实测**；baked 引用、Play 时间连帧、姿势/Blendshape 注入、十视角为**编辑器 / Play 态记录**；**原生客户端 Face Tracking 与客户端实机效果均 NOT_RUN**（遵守第 11 节消费者边界，截图不冒充实机）。

### 15.1 前置条件与不适用边界

- **适用**：lilToon 2.4.1 的第二发光通道有独立的 map/blend mask；shader 依据 `lil_common_frag.hlsl:1899-1949` 与 `lil_common_functions.hlsl:455-459`——第二发光按 alpha/RGB 应用，且**发光贴图的滚动（UV 动画）与 blend mask 的采样相互独立**。因此可以让 map 滚动、mask 静止，二者叠加互不干扰。此机制是本方案成立的前提；lilToon 版本不同须重新核对这两段。
- **不适用 / 别混**：想让白色高光本身发光或移动 → 走第 8 / 14 节的顶点方案，不是本节；要改网格形态键 → 第 14 节；OSC/VRCFT 实现 → [04-08](04-08-face-tracking-osc-and-repair.md)；本节不产出「客户端已生效」的结论（NOT_RUN）。
- **黑底源图陷阱**：用户给的流星源图是灰阶、**alpha 恒 255**。直接当发光贴图会整张不透明盖住瞳孔。必须把**亮度转成 alpha**（黑=0 透明、白=255），RGB 置白；否则遮罩失效。
- **无独立瞳孔遮罩**：PSD 三层没有现成瞳孔通道，遮罩须从「PSD 黑轮廓 ∩ 基础眼 PNG 暗紫连通域」推导，再向内缩；详情见 15.2。

### 15.2 源、遮蔽区推导与像素回读判据

三层输入（sha256 固定，保证可复现）：基础眼 PNG `139492f3…34d7`、PSD 合成 `fe6363bf…4523`、流星源图 `474ec63d…8069`；**源尺寸均为 4096×4096**，流星源 `alpha_all_255=true`、`is_grayscale=true`。

1. **暗紫域**：基础眼 PNG 中 RGB≈(23,11,25) 的连通域（容差 ±6）；
2. **PSD 黑轮廓**：PSD 合成中 RGB 各 ≤2 的像素；
3. **取交并收缩**：在每侧瞳孔 ROI 内，以实测瞳孔质心为种子各取最大 4-连通域，二者相交得 core，再 `erode(r=1)` 两次（约内缩 2px），高斯模糊 1.2，最后**硬裁到暗紫连通域内**（域外一律 0）；
4. **排除项**：黄色高光、底部棕色反光、青色虹膜区域用**精确颜色谓词**而非粗矩形排除。

本实例回读（L / R）：暗紫连通域 58562 / 58562 px，PSD 黑 72532 / 67418 px，core 56205 / 56155 px，inset 51227 / 51207 px；瞳孔框 L `[913,1659,1071,2123]`、R `[3025,1659,3183,2123]`，框内非零 55582 / 55546 px，强像素（alpha≥128）51209 / 51191 px。四项排除判据——与黄高光重叠、与底部棕反光重叠、与青色虹膜重叠、暗紫域外非零——**全部为 0**；独立读回脚本复核仍全 0。生成的瞳孔遮罩 rgb 全白、alpha 0–255，sha256 `3cabd624…ac91`；发光图 rgb 全白、alpha=源亮度，非零 156820 px、alpha≥128 共 79591 px，sha256 `076b1979…1520`。

### 15.3 材质与贴图参数（仅本实例 Body slot 1）

只给目标 **Body 的 slot 1** 换上独享材质 `M_LilLeo_Body_Eye_WolfPupilMeteor.mat`；**源材质与源网格不改**，不扩到其他眼睛/网格。注意证据目录里的 `M_LilLeo_Body_Eye.mat` 快照是**改动前的原始眼材质**（第二发光关闭），别当成最终配置。

| 项 | 本实例值 | 说明 |
|---|---|---|
| 主发光 `_EmissionBlend` | 0.385（保留原值） | 原眼发光不动，只叠加 |
| 第二发光 blend | 0.8 | 新叠加的流星发光强度 |
| `_Map_ST` scale / offset | (1.161, 1.0) / (-0.0839, 0.12) | 材质最终值；scale 即 ST.xy、offset 即 ST.zw |
| 滚动 | offset.y 正向 +0.10/s | 推荐区间 0.08–0.15/s；本实例取 0.10；生成期相位预测以 offset.y=0 为基线、材质当前 offset.y=0.12。**⚠️ 单轴竖向口径不适用于本效果，现行做法见第 16 节**（二维 `_Emission2ndMap_ScrollRotate`，`_Map_ST` 不动） |
| mask 采样 | linear + Clamp，**静止不滚动** | 用遮罩的 **alpha** 通道 |
| map 采样 | linear + Repeat，**滚动** | 无 mip |
| 相机/渲染 | 无 mipmap | 避免滚动时 mip 抽样闪烁 |

```text
# UV 约定（与 generate.py 一致）
uv_sampled = uv * scale + offset          # Unity _Map_ST.xy = scale, _Map_ST.zw = offset
# 正向动画 offset.y -> 采样向上取样 -> 图形视觉上向下移动
# map 用 Repeat（滚动铺满），mask 用 Clamp（固定在瞳孔区）
# 第二发光 RGB = map.color * map.alpha；blend 再乘 mask.alpha -> map 滚动与 mask 固定互不影响
```

> **⚠️ 上面这段是单向（竖向）口径的边界**：`offset.y` 只给一个方向，屏幕上看到的是「一整条竖着的亮带在滚」，没有头尾，不是流星。现行做法（二维斜向 + 重画贴图）见第 16 节；`ScrollRotate` 的速度语义与符号取反**不要和这里的 offset 混用**。

**这些 scale/offset/速度/坐标全是本模型瞳孔位置的指纹**，换网格必须重跑 15.2 的回读推导，不可直接套值。

### 15.4 分层验证与判据

| 层 | 验证内容 | 本实例结果 |
|---|---|---|
| 1 源校验 | sha256、4096²、灰阶、alpha 恒 255 | 三项源 hash 固定；流星源 alpha 全 255 |
| 2 遮罩校验 | core/inset 像素、瞳孔框非零、四项排除交叠 | L/R 重叠黄高光/棕反光/青虹膜/暗域外**均 0** |
| 3 贴图与相位预测 | 8 个 offset_y 相位下瞳孔内 lit 像素 | L `7859/6732/5167/711/0/0/0/146`，R `0/7966/7603/4967/0/0/0/0`（错相位出现，非恒定亮）；**每相位 mask=0 处 emission>0 的像素恒 0** |
| 4 独立读回复核 | 重读 mask/map 的 sha、排除项、相位泄漏 | sha 一致，排除全 0，各相位 `leak_gt0_where_mask0=0` |
| 5 编辑器 / Play | 真实 baked 引用、`play_pupil_sequence` 连帧、姿势/Blendshape 注入、`play_ten_views` 十视角 | 已记录于证据目录（编辑器/Play 态，非客户端）。**⚠️ 口径限缩见 16.4**：这批只覆盖正面 / 近正面；「十视角」**不等于全向已验**（其后复核只做到前半球 11 视角，后半球与背侧未采样，条件待核对） |

**导入分辨率边界**：源图是 4096²，但在导入设置里 **top-level=2048 与 platform=4096 字段并存**；**必须由 Unity importer 实际读回**才知道最终进包尺寸，**不能由源图 4096 直接判定最终包是 4096**。该项已由 Play 内 + 退出后两次读回闭合：4096×4096、mips=1，map `Repeat` / mask `Clamp`（明细见 16.4 层 2）。

### 15.5 来源与裁决

- 生成脚本 `generate.py` / `verify_sources.py` / `verify_readback.py` 与报告 `_gen_report.json` / `_verify_report.json` / `_readback_report.json`；产物 `T007_pupil_mask.png`、`T007_meteor_map.png`。验证记录应包含：`editor_compare_pupil_phases.png`、`play_pupil_sequence.png`、`play_ten_views.png`、`play_gesture_compare.png`、`play_ft_compare.png`、`play_blink_force.png`、`play_squint_force.png` 等。
- shader 机制依据 lilToon 2.4.1 的 `lil_common_frag.hlsl:1899-1949`、`lil_common_functions.hlsl:455-459`（第二发光 alpha/RGB 应用、map 滚动与固定 mask 独立）。
- **边界裁决**：像素回读与读回脚本证明遮罩不越界、发光不漏到 mask=0；Play/十视角只证明编辑器态视觉；**原生客户端 FT 与客户端实机未执行（NOT_RUN）**，不得据本节宣称「客户端已生效」。

## 16. 斜向 45° 二维滚动（瞳孔流星效果）

> 适用范围：本效果不用于沐梓溪（小狼）Ver.2 当前外观——Body slot 1 保持原材质引用（GUID `a06335e1c24078d4e9ec0535f09da288`），流星材质 GUID `06d9ec4a841bacf4bbf3197e1edc1afb` 在场景内无引用。材质槽恢复方法：把原 `.mat` 放回同一 `sharedMaterials` 下标（官方 2022.3 [`Renderer.sharedMaterials`](https://docs.unity3d.com/2022.3/Documentation/ScriptReference/Renderer-sharedMaterials.html)：它是该 renderer 全部材质的数组；单数 `sharedMaterial`/`material` 只返回首个且是副本，改条目后要整体设回），改前备份原 `.mat` 与槽位 GUID，恢复后场景 `.unity` YAML 中该槽只命中本槽原 GUID、流星 GUID 命中 0（`Assets/…/WolfPupilMeteor/` 下文件仍在 ≠ 仍被引用），且不需要改 `.mat.meta` 的 GUID。实时 Unity、NDMF 预处理与视觉未复核（NOT_RUN）；本节机制与判据适用于其他模型，但不得当作该头像当前外观或验收依据。

**问题与做法**：单轴竖向滚动呈整条竖着的亮带上下移动，观感是大片纵向流动，不是流星划过瞳孔；目标观感是左上→右下、有头有尾的彗星尾迹。做法只改滚动方式与贴图，**不改通道、不改遮罩、不动第一发光**。

**「加个横漂」为什么不算数**（本节最主要的可复用判断）：

- 只给 `ScrollRotate.r` 一个非零值，只会让**原来那条竖直亮带**斜着平移。条带本身是竖的、没有头尾，屏幕上仍是「一块斜着的亮区在走」，不是「一颗带尾迹的流星」。
- 观感 = **（a）运动矢量**（滚动量 / 方向）× **（b）图形自身的形状与朝向**（头尾）。只改 (a) 不重画 (b)，观感不成立 —— 净变更是 **2 个业务文件**（`.mat` 一行 + 贴图整张重画），不是 1 个。

### 16.1 贴图重画：头尾要朝着运动方向

- 新彗星：**头在右下、尾朝左上**，与运动同向；尾部永远拖在运动反方向（对比图 `map_old_vs_new.png`：大片的纵向条带即上述问题形态）。
- 判据（像素层）：连帧里对亮区做 PCA，主轴角应稳定在运动方向附近 —— 本实例 **46.8°–49.6°**，拖尾斜率 **1.07–1.14**（≈47°–49°）。
- **入场帧的 PCA 不能当判据**：`ph=.3147` 帧主轴读到 −81.5°/−84.7°，那是因为彗星刚进瞳孔、可见像素只有几十点、形状被 ROI 裁切；拖尾角要取**中段可见像素 ≥400 的帧**。
- 原 `T007_meteor_map.png` sha `076b1979…1520` → 新 `256d880b…3504`；**瞳孔遮罩 `T007_pupil_mask.png` 与两个 `.meta` 字节未变** —— 遮罩只定义「能亮的范围」，不随运动方向改。

### 16.2 滚动机制：`ScrollRotate` 是「速度」不是「偏移」，方向与屏幕相反

本机 lilToon 2.4.1 包内 `Shader/Includes/lil_common_functions.hlsl:455-460` 读回：

```hlsl
float2 lilCalcUV(float2 uv, float4 uv_st, float4 uv_sr)
{
    float2 outuv = uv * uv_st.xy + uv_st.zw;
    outuv = lilRotateUV(outuv, uv_sr.z + uv_sr.w * LIL_TIME) + frac(uv_sr.xy * LIL_TIME);
    return outuv;
}
```

- **单位是速度**：`ScrollRotate.xy` 乘 `LIL_TIME` 再加 `frac` ⇒ **UV/秒**，不是静态偏移；`uv_sr.z/.w` 是旋转角 / 角速度（本实例 0/0，不动）。
- **顺序**：ST 先算，滚动量**加在 ST 之后** ⇒ 改滚动不动 ST，改 ST 不动滚动，两者互不覆盖。
- **方向反号**：offset 增大 ⇒ 采样窗朝 +uv 走 ⇒ 画面里的图形朝 −u/−v 走。要**屏幕右下**，就得给 `r<0, g>0`（采样朝左上）。本实例 `(-0.05, +0.05, 0, 0)`，两轴等幅 ⇒ 45°。**只凭符号直觉一定会写反**，必须按屏幕实测复核。
- **别用 1/|v| 反推观感节律**：`frac` 让相位每 `1/|v|` 秒硬回卷（0.05 → 20 s），接缝靠贴图 `Repeat` 掩盖；而屏幕上「一颗流星穿过瞳孔」是**贴图里那颗图形扫过瞳孔区的时长**，本实例连帧实测单次可见 ≈1.5 s、整段 GIF 覆盖 3.35 s。相位周期 ≠ 观感节律，节律以连帧为准。
- **最小改法（模板）**：`.mat` 只差一行 —— `_Emission2ndMap_ScrollRotate {r:0,g:0.1,b:0,a:0}` → `{r:-0.05,g:0.05,b:0,a:0}`；`_Map_ST`(1.161,1)/(-0.0839,0.12)、第二发光 blend 0.8、第一发光 `_EmissionBlend` **0.385 全部不动**。

### 16.3 这三样不要动

1. **第一发光 0.385 原值保留**：第二发光是**叠加**，不是替代；动了主发光就分不清亮度来自哪一路，也会改掉眼睛原有基线。
2. **UV0 + 静止遮罩**：`LIL_GET_EMITEX` 用 map 自己的 `_ST/_ScrollRotate`，`LIL_GET_EMIMASK` 用**遮罩自己的**（`lil_common_macro.hlsl:2342-2343`）⇒ map 滚、mask 定，天然独立；遮罩保持 `Clamp`、不滚。
3. **map 的 `Repeat` + 无 mip**（mips=1 / Uncompressed）：滚动必然越过 0..1，`Clamp` 会在边缘拉出硬边；带 mip 时斜向滚动会出现采样闪烁。

### 16.4 分层验证与判据（实际覆盖到哪一层）

| 层 | 判据 | 本实例结果 |
|---|---|---|
| 1 变更面 | 只允许 2 个业务文件变 | 15 项保护哈希全不变；场景 `.unity` sha 未变；`.mat` 差分只 1 行 |
| 2 导入读回 | Play 内 + 退出后各一次，两次一致 | 4096²、mips=1、RGBA32、maxTextureSize 4096、Uncompressed、sRGB=False、alphaSource=FromInput、**map=Repeat / mask=Clamp** |
| 3 屏幕方向 | 图像坐标 `dx>0` 且 `dy>0` 至少 3 个样点 | 双眼 4 个样点均 dx>0、dy>0（`ph .3472→.3679` 段，见下表） |
| 4 双眼同相 / 镜像 | 双眼逐帧 `|Δdx|`、`|Δdy|` | 全部 ≤**2.5 px** ⇒ 同向同相位；**本网格不是镜像 UV** |
| 5 形状 | 中段帧 PCA 主轴 / 斜率 | 46.8°–49.6° / 1.07–1.14 |
| 6 高光不被点亮 | 高光区域 on/off 差 | 每眼**137 px**（亮度>200），31 帧差**恒 0**，均值 255.0→255.0 |
| 7 越界 | 两瞳孔框各外扩 6 px **之外**的差异像素 | 31 帧**恒 0**（静态 mask 把改动锁在检查覆盖范围内） |
| 8 视角 | 无漏光 / 无异常 | **只有前半球 11 视角**（方位 −60…+60 每 15°，+ 俯 25° / 仰 20°）缩略片目视；**后半球与背侧未采样，不成立「全向十视角已验」，条件待核对** |

主样本（1280×720 / ortho 0.030 / cam (0,0.6885,0.6) rot(0,180,0)；dx/dy 相对各自瞳孔质心，图像 y 向下 ⇒ `dy>0` = 屏幕向下）：

| t | ph | 左眼 head dx/dy | 右眼 head dx/dy | PCA | 拖尾斜率 | 框外差异 |
|---|---|---|---|---|---|---|
| 366.29 | .3147 | −20.9 / −28.1 | −18.9 / −27.8 | −81.5°（入场，不作判据） | — | 0 |
| 366.51 | .3256 | −12.7 / −19.5 | −10.2 / −18.3 | 48.7° | 1.14 | 0 |
| 366.73 | .3363 | −2.7 / −9.0 | −1.3 / −8.5 | 46.8° | 1.07 | 0 |
| 366.94 | .3472 | +9.1 / +3.5 | +10.0 / +3.7 | 47.2° | — | 0 |
| 367.05 | .3525 | +15.9 / +10.9 | +16.3 / +10.8 | 49.6° | — | 0 |
| 367.36 | .3679 | +19.7 / +14.7 | +19.5 / +14.1 | 46.8° | — | 0 |

- 瞳孔质心 L (289.3, 368.3) / R (989.5, 368.4)；材质作用域只有 **Body slot 1**，遮罩覆盖 7939 screen px @1280×720。
- 节奏：一次穿越约 1.5 s 可见，`diff` 峰值 225/255 只落在亮头 2–3 px 核心。

### 16.5 可复用原则（换模型照抄这几条，**不要照抄数值**）

1. **运动 = 矢量 × 形状**：先定屏幕轨迹（右/下/斜多少度）→ 按 16.2 取反算 `ScrollRotate.xy` → **重画贴图让头尾朝向运动方向**。少做任何一步，观感都不成立。
2. **要「划过」就得有头尾**：头亮、尾衰减；亮头 2–3 px 核心即可，diff 峰值自然集中在那里（本实例 225/255）。
3. **采样方向与屏幕方向相反**，符号以实测为准；两轴等幅 = 45°。
4. **双眼分别采样，并判镜像**：L/R 的 UV 是否镜像取决于网格，同一滚动量在镜像 UV 下会往反方向走。判据是双眼逐帧 `|Δdx|`、`|Δdy|`；本实例非镜像（≤2.5 px）。**「左眼对、右眼反」是真实可能的故障形态，只看一只眼会漏判。**
5. **遮罩管边界、滚动管运动**：遮罩静止 + `Clamp`，只让 map 滚；`Repeat` 只给 map。
6. **叠加通道只做加法**：第一发光与 blend 底值不动，否则分不清「亮」来自哪一路。
7. **改完先算净变更**：`.mat` 只该差那一行、贴图只该差那张图、`.meta`/场景/其它 `.mat` 字节不变才算干净 —— 这比「看起来没问题」可靠。

### 16.6 来源与裁决

- 验证记录应包含：变更表 / 样点表 / 判据、逐帧 `ph/dx/dy/pca/outside` 统计、一周期 15 帧接触表、三时刻 on 与**同 `_Time`** 的 effect-off 对照、单眼特写左右并列 GIF、双眼 GIF、`map_old_vs_new.png`、`views_eleven_front_close.png`、`blink_squint.png`、`PROTECT_HASHES_before/after.txt`。
- 机制依据（**本机包内 2.4.1 源码读回**）：`lil_common_functions.hlsl:455-460`（ST 之后叠加 `frac(uv_sr.xy*_Time)`、旋转 `z+w*_Time`）、`lil_common_macro.hlsl:2342-2343`（EMITEX / EMIMASK 各用自己的 `_ST/_ScrollRotate`）、`lil_common_frag.hlsl:1945`（`emission2ndBlend = _Emission2ndBlend * blink * emission2ndColor.a` ⇒ **贴图 alpha 即强度**）。
- 上游同版源码与通用文档：<https://github.com/lilxyzw/lilToon/blob/e698a2f791bd28dd1aabf227c74f14bedeca3587/Assets/lilToon/Shader/Includes/lil_common_functions.hlsl>、<https://lilxyzw.github.io/lilToon/ja_JP/base/uv.html>。**通用文档没有把 `ScrollRotate` 两个分量（速度语义 / 方向 / 与 ST 的先后）讲清楚**，口径以当前版本源码为准；未重新联网抓取上游，行号与行为来自本机 2.4.1 包内同文件读回。

## 17. 参考来源

- VRChat 官方：<https://creators.vrchat.com/avatars/face-tracking/>（Blendshapes Set 精确同名驱动、多 Tracking Key 共享 blendshape、Multiplier、Default Weight、可建只含眼睑映射的 Set）、<https://creators.vrchat.com/avatars/face-tracking/osc>（gaze 8 通道）。
- SDK 源码：`VRCAvatarDescriptorEditor3EyeLook.cs:132-142`、`FaceTrackingBlendshapesSetDrawer.cs:532`、`FaceTrackingAutoFill.cs:56-64`。
- 关键脚本（工程内）：`PLAN002FTNativeBuild.cs`、`PLAN002Gm.cs`、`Body_FTGaze.asset`；版本快照 Unity 2022.3.22f1c1 / SDK 3.10.6 / MA 1.18.7 / NDMF 1.14.8 / AAO 1.9.21 / VRCFury 1.1442.0 / lilToon 2.4.1。
