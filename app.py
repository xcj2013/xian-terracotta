import streamlit as st
import pandas as pd
import plotly.express as px
import random

st.set_page_config(page_title="西安兵马俑·数字探索", layout="wide")
st.markdown("""
<style>
    /* 强制所有 st.title 变大 */
    .stMarkdown h1, .stTitle, .stApp h1 {
        font-size: 68px !important;
        font-weight: 700 !important;
    }
</style>
""", unsafe_allow_html=True)
st.markdown("""
<style>
    /* 强力覆盖所有文本类 */
    .stApp, .stMarkdown, .stRadio, .stSelectbox, .stButton, .stCaption, .stText, .stWrite {
        font-size: 20px !important;
    }
    .stSidebar .stRadio label, .stSidebar .stSelectbox label, .stSidebar .stMarkdown {
        font-size: 20px !important;
    }
    .stRadio label, .stCheckbox label {
        font-size: 20px !important;
        line-height: 2.2 !important;
    }
    .stButton button {
        font-size: 20px !important;
        padding: 0.7rem 1.4rem !important;
    }
    .stSubheader {
        font-size: 28px !important;
    }
    .stHeader {
        font-size: 32px !important;
    }
    /* 确保所有p、li、div中的文字都变大 */
    p, li, div, span, label {
        font-size: 20px !important;
    }
    /* 侧边栏标题单独 */
    .stSidebar h1 {
        font-size: 30px !important;
    }
</style>
""", unsafe_allow_html=True)
page = st.sidebar.radio(
    "选择章节",
    ["首页", "历史背景", "科技工艺", "千人千面", "保护传承", "未解之谜", "知识挑战", "结语"]
)

lang = st.sidebar.selectbox("语言 / Language", ["中文", "English"])

# ================== 首页 ==================
if page == "首页":
    st.markdown(
        f"<h1 style='font-size: 108px; font-weight: 700;'>{'秦始皇兵马俑 —— 世界文化遗产' if lang == '中文' else 'The Terracotta Army'}</h1>",
        unsafe_allow_html=True
    )
    st.image("images/shouye.jpg",
             caption="兵马俑一号坑" if lang == "中文" else "Pit 1",
             use_container_width=True)
    
    if lang == "中文":
        st.write("""
        兵马俑，即秦始皇陵兵马俑，位于陕西省西安市临潼区，是秦始皇陵的陪葬坑。
        1974年被发现，1987年被联合国教科文组织列入《世界遗产名录》。
        坑内出土约8000件陶俑、陶马，以及大量青铜兵器，被誉为"世界第八大奇迹"。
        （数据来源请以秦始皇帝陵博物院官网为准）
        """)
    else:
        st.write("""
        The Terracotta Army is a collection of terracotta sculptures depicting the armies of Qin Shi Huang, 
        located in Lintong District, Xi'an, Shaanxi Province. Discovered in 1974, it was inscribed as a UNESCO 
        World Heritage Site in 1987. Approximately 8,000 pottery soldiers, horses, and numerous bronze weapons 
        have been unearthed, earning it the title of the "Eighth Wonder of the World".
        (Please verify data with the official website of the Emperor Qinshihuang's Mausoleum Site Museum)
        """)

    st.divider()

    # ----- 参观路线规划器（双语） -----
    st.subheader("🗺️ 选择你的参观路线" if lang == "中文" else "🗺️ Choose Your Tour Route")
    
    if lang == "中文":
        route = st.radio(
            "根据你的时间，推荐不同玩法：",
            ["⚡ 精华1小时（一号坑+陈列厅）", "🔍 深度考古3小时（全坑+修复区）", "🏛️ 全览5小时（含数字体验中心）"]
        )
    else:
        route = st.radio(
            "Recommended tours based on your time:",
            ["⚡ 1-Hour Express (Pit 1 + Exhibition Hall)", "🔍 3-Hour Archaeology Deep Dive (All Pits + Restoration Area)", "🏛️ 5-Hour Full Coverage (incl. Digital Experience Center)"]
        )

    if route in ["⚡ 精华1小时（一号坑+陈列厅）", "⚡ 1-Hour Express (Pit 1 + Exhibition Hall)"]:
        if lang == "中文":
            st.success("""
            ✅ **精华速通版 · 一小时打卡攻略**

            **📍 第一站：一号坑（南门进，北门出）**
            - 这是三个坑中最大的一个，**东西长230米，宽62米**，面积相当于两个标准足球场。
            - **必看焦点**：站在北侧观景台俯瞰全景，你能数出前排**3排"敢死队"先锋**（他们不穿盔甲，只穿布衣，代表秦军最勇猛的先头部队）。
            - **冷知识**：坑内出土的青铜剑表面有一层**约10微米的铬盐氧化层**，这种防锈技术比西方早了近2000年。

            **📍 第二站：文物陈列厅（紧邻一号坑出口）**
            - **必看焦点**：陈列厅里有两件"镇馆之宝"——**"高级军吏俑"（将军俑）** 和 **"跪射俑"** 。跪射俑的鞋底花纹清晰可见，针脚粗细均匀，反映了秦代工匠惊人的写实能力。
            - **隐藏彩蛋**：留意铜车马上的**伞柄机关**，它装有齿轮结构，可以随时调整遮阳角度，体现了古代机械工程智慧。

            **⏰ 时长与体力**：全程约70分钟，室内平路无台阶，体力消耗 ⭐（低）。
            **🛍️ 收尾提示**：出口处的文创店有"兵马俑盲盒"和"纪念币"，可以快速带个纪念品。
            """)
        else:
            st.success("""
            ✅ **Express Tour · 1-Hour Highlights**

            **📍 Stop 1: Pit 1 (Enter via South Gate, Exit via North Gate)**
            - The largest of the three pits, **230 meters long and 62 meters wide**, about the size of two soccer fields.
            - **Must-see**: Stand on the north viewing platform to see the **3 rows of "suicide squad"** in front (unarmored warriors, representing the bravest vanguard).
            - **Fun fact**: Bronze swords found here have a **10-micron chromium oxide layer**, an anti-rust technology 2,000 years ahead of the West.

            **📍 Stop 2: Exhibition Hall (next to Pit 1 exit)**
            - **Must-see**: Two treasures – the **"Senior Military Officer" (General)** and the **"Kneeling Archer"**. The kneeling archer's shoe soles have clear stitching patterns, showing astonishing realism.
            - **Hidden gem**: The bronze chariot has a **geared umbrella handle** that could adjust its angle – brilliant ancient engineering.

            **⏰ Duration & Effort**: ~70 minutes, flat indoor walk, stamina ⭐ (low).
            **🛍️ Final tip**: Gift shops sell "Terracotta blind boxes" and commemorative coins near the exit.
            """)

    elif route in ["🔍 深度考古3小时（全坑+修复区）", "🔍 3-Hour Archaeology Deep Dive (All Pits + Restoration Area)"]:
        if lang == "中文":
            st.info("""
            🔎 **考古迷专线 · 三小时深度探索**

            **📍 第一站：一号坑（宏观感受）**
            - 先别急着看细节，站在入口处深呼吸，感受 **8000多件陶俑组成的"地下军团"** 带来的压迫感。注意观察方阵的**左右两侧**，那里有面向外侧的"翼卫"，防止敌军从侧翼包抄。

            **📍 第二站：三号坑（地下指挥部）**
            - 虽然面积只有**520平方米**（约为一号坑的1/27），但它是整个军阵的"大脑"。
            - **必看焦点**：坑内出土的**鹿角**和**战车残骸**，考古学家推测这里是战前占卜和祭祀的场所。看坑内的**通道布局**，它是倒"凹"字形，象征"运筹帷幄"的军事指挥部。

            **📍 第三站：二号坑（混合兵种展示）**
            - 这里阵容最豪华，集**车兵、骑兵、弩兵**于一体。
            - **必看焦点**：寻找那尊保存最完好的 **"跪射俑"** ，他左腿蹲、右腿跪，姿态稳定，是古代弩兵的标准射击姿势。注意他**右侧的发髻**，偏右表示他是军中的"右撇子"射手。
            - **进阶观察**：对比周围陶俑的**腹部**和**甲片**，高级军官的甲片更细密（用"鱼鳞甲"），普通士兵的甲片更宽大。

            **📍 第四站：修复工作区（玻璃幕墙）**
            - 透过玻璃，你能看到**文物修复师**正在拼对碎片。一件陶俑从上千片碎渣到重新站立，平均需要**3到5年**时间。
            - **冷知识**：陶俑原本是彩色的，出土后 **15秒内** 彩绘就会因氧化而卷曲脱落。修复师现在用"聚乙二醇"加固液来留住颜色。

            **⏰ 时长与体力**：约3.5小时，体力消耗 ⭐⭐⭐（中高）。**建议**租用电子讲解器（20元/台）。
            """)
        else:
            st.info("""
            🔎 **Archaeology Tour · 3-Hour Deep Dive**

            **📍 Stop 1: Pit 1 (Big Picture)**
            - Don't rush details. Stand at the entrance to feel the **"underground army" of 8,000 warriors**. Look at the **flanks** – there are "wing guards" facing outward to protect against enemy flanking.

            **📍 Stop 2: Pit 3 (Underground Command)**
            - Only **520 sq meters** (1/27 of Pit 1), but the "brain" of the army.
            - **Must-see**: **Deer antlers** and **chariot remains** suggest pre-battle divination rituals. The pit layout is an inverted "U" shape, symbolizing a military command center.

            **📍 Stop 3: Pit 2 (Mixed Forces)**
            - The most diverse pit, combining **chariots, cavalry, and crossbowmen**.
            - **Must-see**: The best-preserved **"Kneeling Archer"** – left knee down, right knee up, stable shooting posture. Notice his **right side bun** – it suggests he was right-handed.
            - **Advanced tip**: Compare armor – officers have finer "fish-scale" armor, soldiers have larger plates.

            **📍 Stop 4: Restoration Workshop (Glass Wall)**
            - Watch **restorers** piecing together fragments. One warrior takes **3 to 5 years** to restore from thousands of pieces.
            - **Fun fact**: Warriors were originally painted; colors oxidize and peel within **15 seconds** of excavation. Conservators use consolidants to preserve remaining pigments.

            **⏰ Duration & Effort**: ~3.5 hours, stamina ⭐⭐⭐ (moderate-high). **Recommend** renting an audio guide (¥20).
            """)

    else:  # 全览5小时
        if lang == "中文":
            st.warning("""
            🏛️ **全览深度版 · 五小时文化苦旅**

            **📍 第一至三站（常规三坑）**：
            - 按照 **一号坑 → 三号坑 → 二号坑** 的顺序走完前三个核心展区，建立从"主力部队"到"指挥部"再到"特种部队"的完整军事认知。

            **📍 第四站：数字体验中心（重磅推荐）**
            - 利用 **投影映射** 和 **VR设备**，复原了兵马俑刚完工时的"出厂状态"。
            - **震撼场景**：看到将军俑穿着**紫色**（秦代尊贵色）、**朱红**、**粉绿**的华丽战袍，完全颠覆你对兵马俑"灰扑扑"的刻板印象。

            **📍 第五站：陵区外围漫步（可选）**
            - 沿着封土堆外围走半圈，感受**南倚骊山，北临渭水**的帝王风水格局。
            - **现实数据**：土壤探测显示封土堆下可能存在**超标的汞（水银）**，印证了《史记》的记载。

            **⏰ 时长与体力**：5小时以上，体力消耗 ⭐⭐⭐⭐⭐（极高）。**硬性要求**：穿软底运动鞋，带足水。
            **🎁 终极彩蛋**：出口处有"修兵马俑"互动盖章机，可盖"文物修复师"限定印章。
            """)
        else:
            st.warning("""
            🏛️ **Full Coverage · 5-Hour Cultural Journey**

            **📍 Stops 1–3 (Three Main Pits)**:
            - Follow **Pit 1 → Pit 3 → Pit 2** to understand the full military structure: main force → command → special forces.

            **📍 Stop 4: Digital Experience Center (Highly Recommended)**
            - Using **projection mapping** and **VR**, see the warriors in their original "factory-fresh" colors.
            - **Stunning scene**: See generals in **purple** (Qin's noble color), vermilion, and light green – completely changing the "gray" stereotype.

            **📍 Stop 5: Mausoleum Perimeter Walk (Optional)**
            - Walk half-circle around the burial mound to experience the geomantic layout: **Mount Li to the south, Wei River to the north**.
            - **Real data**: Soil tests show potential **mercury anomalies** under the mound, confirming historical records.

            **⏰ Duration & Effort**: 5+ hours, stamina ⭐⭐⭐⭐⭐ (very high). **Must**: wear sneakers, bring plenty of water.
            **🎁 Final surprise**: Look for the "Restore a Warrior" stamp machine near the exit for a limited-edition souvenir stamp.
            """)

# ================== 历史背景 ==================
elif page == "历史背景":
    st.header("历史背景" if lang == "中文" else "Historical Background")
    st.image("images/diyi.jpg",
             caption="秦始皇陵封土堆" if lang == "中文" else "Mausoleum Mound",
             use_container_width=True)
    st.caption("📷 图片来源：Pexels" if lang == "中文" else "📷 Photo: Pexels")
    if lang == "中文":
        st.write("""
        秦始皇（前259年—前210年），嬴姓，名政，13岁继承王位，22岁亲政。公元前221年，他兼并六国，建立了中国历史上第一个统一的中央集权封建王朝。他认为自己"功盖三皇，德过五帝"，故创"皇帝"称号，自称"始皇帝"。

        秦始皇即位后不久，便开始在骊山（今陕西临潼）为自己营建陵墓。统一六国后，他更是从全国征调70余万刑徒加紧修筑，前后历时37年才基本完工。据《史记》记载，地宫"以水银为百川江河大海""上具天文，下具地理"，藏满奇珍异宝，并设有暗箭机关防盗。

        兵马俑正是这座庞大陵墓的陪葬坑。秦始皇一生征战，希望死后仍能拥有威武的地下军团，因此在营建陵墓的同时，组织工匠开始了兵马俑坑的建造。1974年，当地农民打井时偶然发现了这些陶俑碎片，沉睡两千多年的"地下军团"才重见天日。1987年，秦始皇陵及兵马俑坑被联合国教科文组织列入《世界遗产名录》。
        """)
    else:
        st.write("""
        Qin Shi Huang (259 BC – 210 BC), born Ying Zheng, ascended the throne of Qin at age 13 and began ruling at 22. In 221 BC, he conquered the six rival states and established the first unified, centralized feudal empire in Chinese history. Believing his achievements surpassed those of legendary "Three Sovereigns" and "Five Emperors," he created the title "Emperor" and called himself the "First Emperor".

        Shortly after becoming king, he began constructing his mausoleum at Mount Li (Lintong, Shaanxi). After unifying China, he conscripted over 700,000 convicts to accelerate the construction, which took 37 years to complete. According to Records of the Grand Historian, the underground palace featured "rivers of mercury simulating the seas," "astronomical charts on the ceiling and geographical models on the floor," was filled with treasures, and equipped with crossbow traps to deter robbers.

        The Terracotta Army was built as the mausoleum's burial pits. Having spent his life conquering, Qin Shi Huang wanted an underground army to guard him in the afterlife, so he ordered the construction of the Terracotta pits alongside the mausoleum. In 1974, local farmers accidentally discovered pottery fragments while digging a well, bringing the "underground army," buried for over two millennia, back to light. In 1987, UNESCO inscribed the Mausoleum of the First Qin Emperor and the Terracotta Warriors on the World Heritage List.
        """)

# ================== 科技工艺 ==================
elif page == "科技工艺":
    st.header("科技与工艺" if lang == "中文" else "Technology & Craftsmanship")
    st.image("images/dier.jpg",
             caption="秦代青铜兵器" if lang == "中文" else "Qin Bronze Weapons",
             use_container_width=True)
    st.caption("📷 图片来源：Pexels" if lang == "中文" else "📷 Photo: Pexels")
    
    # ----- 数据可视化（双语） -----
    if lang == "中文":
        st.subheader("📊 兵马俑数据看板（考古统计）")
        df_area = pd.DataFrame({
            '坑位': ['一号坑', '二号坑', '三号坑'],
            '面积(平方米)': [14260, 6000, 520]
        })
        fig1 = px.bar(df_area, x='坑位', y='面积(平方米)', 
                      title='兵马俑坑位面积对比', 
                      color='坑位',
                      text='面积(平方米)')
        fig1.update_traces(textposition='outside')
        fig1.update_layout(xaxis_title="坑位", yaxis_title="面积（平方米）")
        st.plotly_chart(fig1, use_container_width=True)

        df_type = pd.DataFrame({
            '兵种': ['步兵', '车兵', '骑兵', '其他（含指挥、后勤）'],
            '数量': [6000, 1000, 800, 200]
        })
        fig2 = px.pie(df_type, values='数量', names='兵种', 
                      title='兵马俑兵种估算比例',
                      color_discrete_sequence=px.colors.sequential.RdBu)
        fig2.update_traces(textposition='inside', textinfo='percent+label')
        st.plotly_chart(fig2, use_container_width=True)

        st.caption("📌 **数据来源**：秦始皇帝陵博物院（考古推算约数，仅供参考）")
    else:
        st.subheader("📊 Terracotta Data Dashboard (Archaeological Estimates)")
        df_area = pd.DataFrame({
            'Pit': ['Pit 1', 'Pit 2', 'Pit 3'],
            'Area (sq m)': [14260, 6000, 520]
        })
        fig1 = px.bar(df_area, x='Pit', y='Area (sq m)', 
                      title='Comparison of Pit Areas',
                      color='Pit',
                      text='Area (sq m)')
        fig1.update_traces(textposition='outside')
        fig1.update_layout(xaxis_title="Pit", yaxis_title="Area (sq m)")
        st.plotly_chart(fig1, use_container_width=True)

        df_type = pd.DataFrame({
            'Type': ['Infantry', 'Chariot', 'Cavalry', 'Others (command, logistics)'],
            'Count': [6000, 1000, 800, 200]
        })
        fig2 = px.pie(df_type, values='Count', names='Type', 
                      title='Estimated Ratio of Troop Types',
                      color_discrete_sequence=px.colors.sequential.RdBu)
        fig2.update_traces(textposition='inside', textinfo='percent+label')
        st.plotly_chart(fig2, use_container_width=True)

        st.caption("📌 Data are archaeological approximations. Please verify with the official museum website.")

    st.divider()

    # ----- 科技工艺文字（双语） -----
    if lang == "中文":
        st.write("""
        兵马俑的出土，展现了秦代高度发达的科技与工艺水平。

        **制作工艺——"模塑结合"**
        兵马俑采用"模塑结合"的标准化生产工艺：头部、手臂、躯干等部件先用模具预制，再由工匠进行面部细节的个性化雕刻。这种工艺既保证了生产效率，又实现了"千人千面"的艺术效果。

        **青铜兵器——领先世界的防锈技术**
        坑内出土了超过4万件青铜兵器，包括剑、戈、矛、弩机等。检测发现，部分青铜剑表面有一层约10微米的铬盐氧化层，这种防锈技术比西方早了近2000年。部分铜剑至今仍锋利如新，令人叹为观止。

        **彩绘工艺——"生漆底层+矿物颜料"**
        研究表明，兵马俑彩绘具有"生漆底层+矿物颜料"的独特双层结构。颜料包括朱红、粉绿、赭石等10多种颜色，其中还分析出一种尚未在自然界中发现的紫色颜料——硅酸铜钡，对研究中国古代颜料史具有重大意义。

        **标准化与个性化的统一**
        秦代工匠在统一的规制下，通过模具和手工雕刻的结合，既保证了军队阵列的整齐划一，又让每个陶俑拥有独特的面貌和神态，体现了中国古代工程管理的非凡智慧。
        """)
    else:
        st.write("""
        The discovery of the Terracotta Army showcases the highly advanced technology and craftsmanship of the Qin Dynasty.

        **Craftsmanship – "Modular + Individual" Production**
        The warriors were produced using a standardized "modular + individual" process: heads, arms, and torsos were first mass-produced using molds, then artisans carved unique facial details by hand. This process ensured both production efficiency and the artistic effect of "a thousand faces".

        **Bronze Weapons – Anti-Rust Technology Ahead of Its Time**
        Over 40,000 bronze weapons have been unearthed, including swords, daggers, spears, and crossbow triggers. Tests reveal that some bronze swords are coated with a layer of chromium salt oxide about 10 microns thick – an anti-rust technology that predates the West by nearly 2,000 years. Some swords remain razor-sharp even today.

        **Polychrome Painting – "Lacquer Base + Mineral Pigments"**
        Research shows the warriors' paint has a unique dual-layer structure of "lacquer base + mineral pigments". More than 10 colors were used, including vermilion, light green, and ochre. Among them, a purple pigment (barium copper silicate) previously unknown in nature was identified – a discovery of great significance for the study of ancient Chinese pigment history.

        **Unity of Standardization and Individuality**
        Under unified regulations, Qin artisans combined molds with hand-carving to ensure both the uniform order of the army and the unique face and expression of each warrior, demonstrating the remarkable wisdom of ancient Chinese engineering management.
        """)

# ================== 千人千面 ==================
elif page == "千人千面":
    st.header("千人千面的艺术密码" if lang == "中文" else "Art of a Thousand Faces")
    st.image("images/disi.jpg",
             caption="陶俑面部特写" if lang == "中文" else "Warrior Facial Details",
             use_container_width=True)
    st.caption("📷 图片来源：Pexels" if lang == "中文" else "📷 Photo: Pexels")
    if lang == "中文":
        st.write("""
        兵马俑最令人惊叹的艺术成就，便是"千人千面"——近8000尊陶俑，几乎找不到两张完全相同的面孔。

        **八种基本脸型**
        秦俑的面部特征可归纳为目、国、用、甲、田、由、申、风等八种基本脸型。这些脸型反映了中国人的面部共性特征。

        **细节千变万化**
        除脸型外，工匠们还通过发型、胡须、表情、神态的丰富变化，创造出形态各异的陶俑。有的表情冷峻严肃，有的神态温和沉静。据研究，出土的兵马俑均为单眼皮，这可能与当时的人种特征或军队需要严肃表情有关。

        **写实主义的巅峰**
        兵马俑突破了大型群雕"千人一面"的难关，实现了"神形统一"。著名考古学家袁仲一曾评价，秦俑雕塑群"具有整体的宏伟、磅礴和强烈的抒情性，局部的严谨和写实的记忆性"。
        """)
    else:
        st.write("""
        The most astonishing artistic achievement of the Terracotta Army is its "thousand faces" – among nearly 8,000 warriors, almost no two faces are identical.

        **Eight Basic Face Shapes**
        The facial features can be categorized into eight basic face shapes: Mu, Guo, Yong, Jia, Tian, You, Shen, and Feng, reflecting common facial characteristics of Chinese people.

        **Infinite Variations in Details**
        Beyond face shapes, artisans created diverse figures through variations in hairstyles, beards, expressions, and postures. Some have stern expressions, while others appear gentle. All unearthed warriors have single eyelids, possibly related to ethnic traits or the army's need for solemnity.

        **The Peak of Realism**
        The Terracotta Army overcame the common challenge of "identical faces" in large-scale group sculptures, achieving a "unity of spirit and form". Renowned archaeologist Yuan Zhongyi commented that the sculpture group possesses "grandeur, majesty, and strong lyricism as a whole, with rigorous details and realistic memorability".
        """)

# ================== 保护传承 ==================
elif page == "保护传承":
    st.header("保护与传承" if lang == "中文" else "Protection & Heritage")
    st.image("images/disan.jpg",
             caption="文物修复师工作场景" if lang == "中文" else "Conservation Work",
             use_container_width=True)
    st.caption("📷 图片来源：Pexels" if lang == "中文" else "📷 Photo: Pexels")
    if lang == "中文":
        st.write("""
        兵马俑出土时原是通体彩绘的，但彩绘在出土后约15秒就开始变化，4分钟内就会脱水、起翘、剥落。因此，保护与修复工作极具挑战性。

        **"五位一体"保护新模式**
        秦始皇帝陵博物院采取"边发掘、边保护、边开放、边修复、边展示"的"五位一体"新模式，让公众能实时见证文物保护的全过程。

        **科学修复流程**
        每一件兵马俑的修复都要经历系统流程：先通过探伤、检测等"体检程序"，再进行加固、拼对、粘接、补全。修复师使用抗皱缩剂和加固剂联合处理法，在保住色彩的同时减缓褪色速度。

        **数字化保护**
        近年来，三维激光扫描、高光谱色彩分析、AI辅助碎片识别等现代科技被广泛运用。通过数字化手段建立多模态数据库，为兵马俑的虚拟修复和永久存档提供了全新的可能。
        """)
    else:
        st.write("""
        The Terracotta Warriors were originally painted in full color, but the paint begins to change about 15 seconds after excavation and completely dehydrates within 4 minutes. Therefore, conservation and restoration are extremely challenging.

        **The "Five-in-One" Conservation Model**
        The museum has adopted a "five-in-one" model: "excavate, protect, open to the public, restore, and display" simultaneously.

        **Scientific Restoration Process**
        Each warrior undergoes a systematic process: flaw detection, scientific analysis, reinforcement, reassembly, bonding, and restoration. Conservators use a combined treatment to preserve colors while slowing fading.

        **Digital Conservation**
        Modern technologies such as 3D laser scanning, hyperspectral color analysis, and AI-assisted fragment identification are widely applied, enabling virtual restoration and permanent archiving.
        """)

# ================== 未解之谜 ==================
elif page == "未解之谜":
    st.header("未解之谜与科技探测" if lang == "中文" else "Mysteries & Technology")
    st.image("images/diwu.jpg",
             caption="绿脸跪射俑" if lang == "中文" else "Green-faced Archer",
             use_container_width=True)
    st.caption("📷 图片来源：Pexels" if lang == "中文" else "📷 Photo: Pexels")
    if lang == "中文":
        st.write("""
        兵马俑和秦始皇陵至今仍有许多未解之谜，吸引着考古学家和公众的探索。

        **谜团一：地宫真的"以水银为百川"吗？**
        《史记》记载地宫"以水银为百川江河大海"。1981年和2002年，专家两次对封土进行土壤汞含量测量，在封土中心区域确实发现一片强汞异常区。但秦始皇帝陵博物院副院长周萍指出，周边地区两千年来从未出现大规模汞中毒案例。汞异常究竟是地宫水银残留还是局部浓缩，目前尚无定论。

        **谜团二：四号坑为何是空的？**
        兵马俑共有四个坑，其中四号坑几乎是空的。主流推测认为，该坑原计划放置"中央军"，但因秦末农民起义爆发，工程被迫中断。

        **谜团三：秦始皇遗体是否完好？**
        有学者推测，秦始皇遗体可能因水银的保护而保存完好。但由于地宫至今未被发掘，这一谜团仍无法证实。
        """)
    else:
        st.write("""
        The Terracotta Army and the Mausoleum of Qin Shi Huang remain shrouded in many mysteries.

        **Mystery 1: Does the underground palace really have "rivers of mercury"?**
        Records of the Grand Historian mention "rivers of mercury simulating the seas". Soil tests in 1981 and 2002 found a strong mercury anomaly in the central burial area. However, deputy director Zhou Ping noted that no mass mercury poisoning cases have occurred in the area for 2,000 years. Whether the anomaly comes from the underground palace or is a localized concentration remains inconclusive.

        **Mystery 2: Why is Pit 4 empty?**
        There are four pits in total, and Pit 4 is almost empty. The mainstream theory suggests it was intended for the "central army" but was left unfinished due to peasant uprisings at the end of the Qin Dynasty.

        **Mystery 3: Is Qin Shi Huang's body well preserved?**
        Some scholars speculate that the emperor's body might be well preserved due to mercury. However, since the palace has never been excavated, this mystery remains unconfirmed.
        """)

# ================== 知识挑战（原问答和判断题） ==================
elif page == "知识挑战":
    st.header("🧠 知识挑战" if lang == "中文" else "🧠 Knowledge Challenge")
    
    # ----- 知识问答（5道选择题，双语） -----
    if lang == "中文":
        st.subheader("🧠 考古学家挑战（5道深度题）")
    else:
        st.subheader("🧠 Archaeologist Challenge (5 In-Depth Questions)")

    score = 0

    if lang == "中文":
        q1 = st.radio(
            "1. 有学者（陈景元）质疑兵马俑不属于秦始皇，理由不包括以下哪项？",
            ["俑坑离秦陵太远（约1.5-2公里）", "兵马俑服饰有楚国风格", "兵马俑全部为铁制兵器", "战车轮距与秦始皇'车同轨'规制不符"],
            index=None,
            key="q1"
        )
        if q1 == "兵马俑全部为铁制兵器":
            score += 1

        q2 = st.radio(
            "2. 《史记》记载秦始皇陵地宫'以水银为百川江河大海'。关于这一说法的考古争议，以下哪项是正确的？",
            ["1981和2002年土壤检测均未发现任何汞异常", "封土中心区域确实存在汞含量异常，但可能是外部污染导致", "学术界已完全证实地宫中有13000吨水银", "汞检测只做了一次，数据不可信"],
            index=None,
            key="q2"
        )
        if q2 == "封土中心区域确实存在汞含量异常，但可能是外部污染导致":
            score += 1

        q3 = st.radio(
            "3. 兵马俑二号坑出土了一尊极为特殊的'绿脸跪射俑'，面部为淡绿色。以下哪种说法是目前考古界的主流推测？",
            ["工匠不小心涂错了颜色", "代表军中兼具军事与宗教象征的特殊人物（如'傩人'）", "颜料在出土后氧化变成了绿色", "这是秦代'绿色军营'的象征"],
            index=None,
            key="q3"
        )
        if q3 == "代表军中兼具军事与宗教象征的特殊人物（如'傩人'）":
            score += 1

        q4 = st.radio(
            "4. 关于兵马俑的制作工艺，以下哪项是真实的考古发现？",
            ["所有陶俑都是用'活人裹泥'烧制而成", "每个陶俑都是完全独立手工雕塑，没有任何模具", "采用'模塑结合'：头、臂、腿预制后再组装，细节由工匠个性化雕塑", "兵马俑全部在景德镇烧制后运到陕西"],
            index=None,
            key="q4"
        )
        if q4 == "采用'模塑结合'：头、臂、腿预制后再组装，细节由工匠个性化雕塑":
            score += 1

        q5 = st.radio(
            "5. 兵马俑一号坑中有一个'空坑'（四号坑），里面几乎没有陶俑。考古学界对此的主流推测是什么？",
            ["项羽军队曾将这里的陶俑全部搬走", "该坑原本计划放置'中央军'，但因秦末农民起义工程未完工", "该坑是故意留空的祭祀场所", "考古队还没有开始挖掘四号坑"],
            index=None,
            key="q5"
        )
        if q5 == "该坑原本计划放置'中央军'，但因秦末农民起义工程未完工":
            score += 1

        if st.button("📊 提交答案，查看得分"):
            st.write(f"你答对了 **{score}** 题，共5题。")
            if score == 5:
                st.balloons()
                st.success("🎉 Excellent! 你已经达到了考古学本科生的水平！")
            elif score == 4:
                st.info("👍 Amazing! 只差一题就封神，再去'未解之谜'页面找找线索吧！")
            else:
                st.warning("💪 Great! 这些本来就是学术界还在争论的问题，能答对已经很厉害了！")

            # 详细解析（中文）
            st.write("**📖 详细解析**")
            st.write("**第1题**：" + ("✅ 正确。陈景元质疑兵马俑的论点包括距离、服饰风格和车轨问题，但并未质疑兵器材质，因此“全部为铁制兵器”不是他的理由。" if q1 == "兵马俑全部为铁制兵器" else "❌ 错误。正确答案是“兵马俑全部为铁制兵器”。陈景元的质疑集中在距离、服饰和车轨，而非兵器材质。"))
            st.write("**第2题**：" + ("✅ 正确。土壤检测确实在封土中心发现汞异常，但学术界仍存争议，因其可能来自外部污染。" if q2 == "封土中心区域确实存在汞含量异常，但可能是外部污染导致" else "❌ 错误。正确答案是“封土中心区域确实存在汞含量异常，但可能是外部污染导致”。"))
            st.write("**第3题**：" + ("✅ 正确。绿脸俑的主流推测是“傩人”（兼具军事与宗教象征的特殊人物）。" if q3 == "代表军中兼具军事与宗教象征的特殊人物（如'傩人'）" else "❌ 错误。正确答案是“代表军中兼具军事与宗教象征的特殊人物（如'傩人'）”。"))
            st.write("**第4题**：" + ("✅ 正确。考古证实秦俑采用“模塑结合”工艺，模具预制后再手工雕刻细节。" if q4 == "采用'模塑结合'：头、臂、腿预制后再组装，细节由工匠个性化雕塑" else "❌ 错误。正确答案是“采用'模塑结合'：头、臂、腿预制后再组装，细节由工匠个性化雕塑”。"))
            st.write("**第5题**：" + ("✅ 正确。四号坑为空的普遍观点是工程因秦末农民起义而中断。" if q5 == "该坑原本计划放置'中央军'，但因秦末农民起义工程未完工" else "❌ 错误。正确答案是“该坑原本计划放置'中央军'，但因秦末农民起义工程未完工”。"))

    else:  # English
        q1 = st.radio(
            "1. Scholar Chen Jingyuan questioned whether the Terracotta Army belongs to Qin Shi Huang. Which of the following is NOT one of his arguments?",
            ["The pits are too far from the mausoleum (about 1.5–2 km)", "The warriors' clothing has Chu-style features", "The warriors are entirely made of iron weapons", "The chariot track gauge does not match Qin's 'standardized track' policy"],
            index=None,
            key="q1"
        )
        if q1 == "The warriors are entirely made of iron weapons":
            score += 1

        q2 = st.radio(
            "2. Records of the Grand Historian mention 'rivers of mercury simulating the seas' in the underground palace. Which statement about the archaeological mercury anomaly is correct?",
            ["No mercury anomaly was found in soil tests in 1981 and 2002", "Mercury anomaly exists in the central area, but may be due to external pollution", "Academia has fully proven there are 13,000 tons of mercury in the palace", "Only one mercury test was conducted and the data is unreliable"],
            index=None,
            key="q2"
        )
        if q2 == "Mercury anomaly exists in the central area, but may be due to external pollution":
            score += 1

        q3 = st.radio(
            "3. A very special 'Green-faced Kneeling Archer' was unearthed from Pit 2. What is the mainstream archaeological theory regarding its green face?",
            ["The artisan accidentally painted the wrong color", "It represents a special figure with both military and religious symbolism (e.g., 'Nuo' performer)", "The pigment turned green after oxidation during excavation", "It symbolizes the Qin army's 'green camp'"],
            index=None,
            key="q3"
        )
        if q3 == "It represents a special figure with both military and religious symbolism (e.g., 'Nuo' performer)":
            score += 1

        q4 = st.radio(
            "4. Which of the following is an actual archaeological discovery regarding the production process of the Terracotta Warriors?",
            ["All warriors were made by wrapping clay around real people and then firing", "Each warrior was completely hand-sculpted without any molds", "They used a 'modular + individual' process: heads, arms, and legs were pre-made with molds, then artisans carved details", "All warriors were fired in Jingdezhen and then transported to Shaanxi"],
            index=None,
            key="q4"
        )
        if q4 == "They used a 'modular + individual' process: heads, arms, and legs were pre-made with molds, then artisans carved details":
            score += 1

        q5 = st.radio(
            "5. There is a 'Pit 4' that is almost empty. What is the mainstream archaeological theory for this?",
            ["Xiang Yu's army removed all the warriors from this pit", "It was originally planned for the 'Central Army' but was left unfinished due to peasant uprisings at the end of Qin", "It was intentionally left empty as a sacrificial site", "Archaeologists have not yet started excavating Pit 4"],
            index=None,
            key="q5"
        )
        if q5 == "It was originally planned for the 'Central Army' but was left unfinished due to peasant uprisings at the end of Qin":
            score += 1

        if st.button("📊 Submit & Check Score"):
            st.write(f"You got **{score}** out of 5 correct.")
            if score == 5:
                st.balloons()
                st.success("🎉 Excellent! You've reached the level of an archaeology undergraduate!")
            elif score == 4:
                st.info("👍 Amazing! Just one away from perfection – check the 'Mysteries' page for more clues!")
            else:
                st.warning("💪 Great! These are still debated in academia, so you're already doing well!")

            # Detailed Explanations (English)
            st.write("**📖 Detailed Explanations**")
            st.write("**Q1**：" + ("✅ Correct. Chen Jingyuan's arguments include distance, clothing style, and track gauge – he did NOT question the weapon material, so 'entirely made of iron weapons' is NOT his argument." if q1 == "The warriors are entirely made of iron weapons" else "❌ Incorrect. The correct answer is 'The warriors are entirely made of iron weapons'. Chen focused on distance, clothing, and track gauge."))
            st.write("**Q2**：" + ("✅ Correct. A mercury anomaly was found in the central area, but it remains debated as it could be from external pollution." if q2 == "Mercury anomaly exists in the central area, but may be due to external pollution" else "❌ Incorrect. The correct answer is 'Mercury anomaly exists in the central area, but may be due to external pollution'."))
            st.write("**Q3**：" + ("✅ Correct. The mainstream theory is that it represents a 'Nuo' figure with military-religious symbolism." if q3 == "It represents a special figure with both military and religious symbolism (e.g., 'Nuo' performer)" else "❌ Incorrect. The correct answer is 'It represents a special figure with both military and religious symbolism (e.g., \"Nuo\" performer)'."))
            st.write("**Q4**：" + ("✅ Correct. Archaeological evidence confirms the 'modular + individual' process: pre-made molds with hand-carved details." if q4 == "They used a 'modular + individual' process: heads, arms, and legs were pre-made with molds, then artisans carved details" else "❌ Incorrect. The correct answer is 'They used a \"modular + individual\" process'."))
            st.write("**Q5**：" + ("✅ Correct. The mainstream view is that Pit 4 was left unfinished due to the peasant uprisings at the end of Qin." if q5 == "It was originally planned for the 'Central Army' but was left unfinished due to peasant uprisings at the end of Qin" else "❌ Incorrect. The correct answer is 'It was originally planned for the \"Central Army\" but was left unfinished due to peasant uprisings'."))

    st.divider()

    # ----- 是非判断题（双语） -----
    if lang == "中文":
        st.subheader("⚖️ 考古大侦探 · 是非判断题（真/假）")
    else:
        st.subheader("⚖️ Archaeology Detective · True or False")

    score_tf = 0

    if lang == "中文":
        t1 = st.radio(
            "1. 目前已发掘的兵马俑全部为单眼皮（无双眼皮），考古界认为这可能反映了当时的特定人种特征或统一的审美规制。",
            ["正确", "错误"],
            index=None,
            key="tf1"
        )
        if t1 == "正确":
            score_tf += 1

        t2 = st.radio(
            "2. 兵马俑坑出土的所有青铜剑表面均覆盖有10微米的铬盐氧化层，这证明秦代已经拥有标准化的工业防锈生产线。",
            ["正确", "错误"],
            index=None,
            key="tf2"
        )
        if t2 == "错误":
            score_tf += 1

        t3 = st.radio(
            "3. 三号坑面积最小（约520平米），但坑中出土了鹿角，考古学家推测这里不仅是“地下指挥部”，还兼具战前祭祀与占卜功能。",
            ["正确", "错误"],
            index=None,
            key="tf3"
        )
        if t3 == "正确":
            score_tf += 1

        t4 = st.radio(
            "4. 由于现代物探与遥感考古技术已高度成熟，中国考古学界已决定于近期正式启动秦始皇陵地宫的大规模全面发掘。",
            ["正确", "错误"],
            index=None,
            key="tf4"
        )
        if t4 == "错误":
            score_tf += 1

        t5 = st.radio(
            "5. 兵马俑坑整体布局坐西朝东，主力军阵面向东方，这象征着秦军对东方六国的战略威慑与征服意图。",
            ["正确", "错误"],
            index=None,
            key="tf5"
        )
        if t5 == "正确":
            score_tf += 1

        if st.button("📜 提交判断，揭晓真相"):
            st.write(f"你判断正确了 **{score_tf}** 题，共5题。")
            if score_tf == 5:
                st.balloons()
                st.success("🎉 完美的推理！你具备考古学家的严谨思维！")
            elif score_tf >= 3:
                st.info("👏 相当厉害！你对兵马俑的了解已经超越了绝大多数游客！")
            else:
                st.warning("🧐 看来你对细节的把握还需要加强，再仔细看看路线和背景介绍里的蛛丝马迹吧！")
            
            # 详细解析（中文）
            st.write("**📖 详细解析**")
            st.write("**第1题**：" + ("✅ 正确。已发掘的兵马俑确实均为单眼皮，这符合当时的审美或人种特征，考古界普遍认同。" if t1 == "正确" else "❌ 错误。正确答案是“正确”。考古确实发现所有兵马俑均为单眼皮，这是一个已知事实。"))
            st.write("**第2题**：" + ("✅ 正确。题目说“所有”和“标准化生产线”过于绝对，实际上仅有部分兵器有铬盐层，且未形成工业级生产线。" if t2 == "错误" else "❌ 错误。正确答案是“错误”。并非所有青铜剑都有铬盐层，更谈不上标准化生产线。"))
            st.write("**第3题**：" + ("✅ 正确。三号坑确为指挥部，出土鹿角也支持祭祀占卜的功能，这是考古学界的共识。" if t3 == "正确" else "❌ 错误。正确答案是“正确”。三号坑的鹿角遗存为这种功能提供了有力证据。"))
            st.write("**第4题**：" + ("✅ 正确。国家政策明确“不主动发掘帝王陵墓”，因此近期不会大规模发掘秦始皇陵地宫。" if t4 == "错误" else "❌ 错误。正确答案是“错误”。虽然科技进步，但我国文物保护政策不允许主动发掘帝王陵。"))
            st.write("**第5题**：" + ("✅ 正确。兵马俑布局坐西朝东，面向东方六国，确实体现了战略威慑意图。" if t5 == "正确" else "❌ 错误。正确答案是“正确”。这是明确的考古定论。"))

    else:
        t1 = st.radio(
            "1. All excavated Terracotta Warriors have single eyelids (no double eyelids). Archaeologists believe this may reflect the specific ethnic traits or uniform aesthetic standards of that time.",
            ["Correct", "Incorrect"],
            index=None,
            key="tf1"
        )
        if t1 == "Correct":
            score_tf += 1

        t2 = st.radio(
            "2. All bronze swords unearthed from the pits are covered with a 10-micron chromium oxide layer, proving that the Qin Dynasty already had a standardized industrial anti-rust production line.",
            ["Correct", "Incorrect"],
            index=None,
            key="tf2"
        )
        if t2 == "Incorrect":
            score_tf += 1

        t3 = st.radio(
            "3. Pit 3, the smallest (about 520 sqm), contains deer antlers. Archaeologists speculate that it served not only as an 'underground command center' but also had pre-battle sacrificial and divination functions.",
            ["Correct", "Incorrect"],
            index=None,
            key="tf3"
        )
        if t3 == "Correct":
            score_tf += 1

        t4 = st.radio(
            "4. Thanks to modern remote sensing and geophysical technology, Chinese archaeologists have decided to launch a large-scale full excavation of the underground palace of Qin Shi Huang's mausoleum in the near future.",
            ["Correct", "Incorrect"],
            index=None,
            key="tf4"
        )
        if t4 == "Incorrect":
            score_tf += 1

        t5 = st.radio(
            "5. The overall layout of the Terracotta Army pits faces east, with the main army formation facing east, symbolizing the strategic deterrence and conquest intent of the Qin army toward the six eastern states.",
            ["Correct", "Incorrect"],
            index=None,
            key="tf5"
        )
        if t5 == "Correct":
            score_tf += 1

        if st.button("📜 Submit & Reveal the Truth"):
            st.write(f"You got **{score_tf}** out of 5 correct.")
            if score_tf == 5:
                st.balloons()
                st.success("🎉 Perfect deduction! You have the rigorous thinking of an archaeologist!")
            elif score_tf >= 3:
                st.info("👏 Impressive! Your knowledge of the Terracotta Army exceeds that of most visitors!")
            else:
                st.warning("🧐 You need to pay more attention to details – re-read the tour descriptions and background information for clues!")
            
            # Detailed Explanations (English)
            st.write("**📖 Detailed Explanations**")
            st.write("**Q1**：" + ("✅ Correct. All excavated warriors indeed have single eyelids, which reflects the aesthetic or ethnic traits of the time – this is a well-established fact." if t1 == "Correct" else "❌ Incorrect. The correct answer is 'Correct'. Archaeological findings consistently show all warriors have single eyelids."))
            st.write("**Q2**：" + ("✅ Correct. The statement uses 'all' and 'standardized production line' – while some swords have chromium layers, it was not universal nor an industrial standard." if t2 == "Incorrect" else "❌ Incorrect. The correct answer is 'Incorrect'. Not all swords have the coating, and there was no standardized production line."))
            st.write("**Q3**：" + ("✅ Correct. Pit 3 is indeed the command center, and the deer antlers support its sacrificial/divination function – this is widely accepted." if t3 == "Correct" else "❌ Incorrect. The correct answer is 'Correct'. The antler finds provide strong evidence for this function."))
            st.write("**Q4**：" + ("✅ Correct. Chinese policy explicitly prohibits proactive excavation of imperial tombs, so no large-scale excavation will take place in the near future." if t4 == "Incorrect" else "❌ Incorrect. The correct answer is 'Incorrect'. Despite advanced technology, policy does not allow active excavation of emperor mausoleums."))
            st.write("**Q5**：" + ("✅ Correct. The east-facing layout and army formation clearly symbolize deterrence and conquest intent toward the eastern states – this is a firm archaeological conclusion." if t5 == "Correct" else "❌ Incorrect. The correct answer is 'Correct'. This is a definitive archaeological finding."))

# ================== 结语 ==================
elif page == "结语":
    st.header("结语" if lang == "中文" else "Conclusion")
    st.image("images/jieyu.jpg",
             caption="守护历史的永恒之光" if lang == "中文" else "The Eternal Light of Heritage",
             use_container_width=True)
    st.caption("📷 图片来源：Pexels" if lang == "中文" else "📷 Photo: Pexels")
    if lang == "中文":
        st.write("""
        秦始皇兵马俑不仅是中国古代文明的杰出代表，更是全人类共同的文化瑰宝。通过这次数字探索，我们穿越了两千多年的时光，感受到了秦代工匠的智慧与匠心，也看到了现代科技如何为文化遗产的保护与传播注入新的活力。

        兵马俑的魅力在于它既是一本厚重的历史书，也是一座无尽的谜题库。每一个陶俑的面容、每一件兵器的纹路，都在诉说着那个统一帝国的雄心与荣耀。而今天的我们，既是仰望者，也是守护者——守护这些沉默的奇迹，让它们继续在未来的岁月里震撼世界。

        感谢你的探索，愿你对历史的热情永不熄灭。
        """)
    else:
        st.write("""
        The Terracotta Army of Qin Shi Huang is not only an outstanding representative of ancient Chinese civilization but also a shared cultural treasure of all humanity. Through this digital exploration, we have traveled across more than two millennia, witnessing the wisdom and craftsmanship of Qin artisans and seeing how modern technology breathes new life into the preservation and dissemination of cultural heritage.

        The charm of the Terracotta Army lies in its dual nature: it is both a weighty history book and an endless puzzle. Every warrior's face, every pattern on the weapons, speaks of the ambition and glory of that unified empire. Today, we are both admirers and guardians—guardians of these silent marvels, ensuring they continue to astonish the world for generations to come.

        Thank you for exploring. May your passion for history never fade.
        """)