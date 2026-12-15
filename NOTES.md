# 方案淘汰
A 美人泛述版: "beautiful woman, cinematic, golden light" 三场景。淘汰: 脸无可查特征(眼距/眉鼻嘴/发际线全缺), 光无方向/色温, 必漂移成 lookalike。
B 参数堆砌版: seed/CFG/LoRA权重/--cref 全塞。淘汰: 换模型即失效, 不可复述, 占字符挤掉三场景与checklist, 裁判②③要的是文字可查锁。
C 冠军·特征锚版: 一名角色+7项脸锚(脸型/眼距/眉/鼻/嘴/皮肤痣/发际线)+风格光全钉死(medium/palette/texture/key+rim/contrast/K值)+named slots带defaults+三场景只换slot+checklist逐项pass/fail。胜: 每行可查、可粘贴、换角色只换FACE块。
结构预算~980字: FACE~230 STYLE/LIGHT~200 TEMPLATE~200 3SCENES~200 CHECK~150。密度优先, 缩写只用通用词。
