import tkinter as tk
import random as r
root = tk.Tk()
root.state("zoomed")
root.minsize(1100, 600)
root.title("ペンギンクイズ")
root.configure(bg="#e6f8fc")
sv = tk.StringVar()
val_1 = tk.IntVar()
val_2 = tk.IntVar()

q = [#生息地
     "皇帝ペンギンはどこに生息している？",
     "ガラパゴスペンギンが生息するのは？",
     "アデリーペンギンはどのような場所に多く見られる？",
     "フンボルトペンギンはどの海流の名前を持つ地域に生息している？",
     "アフリカペンギンが生息する国は？",
     "フィヨルドランドクレストペンギンはどこに生息している？",
     "リトルペンギンが最も多く見られるのはどの国？",
     "マカロニペンギンが最も多く生息するのはどの地域？",
     "キガシラペンギンはどの国特有の種？",
     "ペンギンが生息していないのはどの地域？",
     #身体構造
     "ペンギンの翼は何と呼ばれている？",
     "ペンギンのフリッパーはどのような形状？",
     "ペンギンのフリッパーを支える骨はどのような特徴がある？",
     "ペンギンの体はどのような脂肪で覆われている？",
     "ペンギンの羽毛はどのような役割を果たしている？",
     "ペンギンの足は体のどの部分に位置している？",
     "ペンギンの骨格は他の鳥類と比べてどう違う？",
     "ペンギンが水中で速く泳ぐためには、どの身体の特徴が役立っている？",
     "ペンギンのくちばしの特徴は何？",
     "ペンギンの首の特徴は何？",
     #繁殖
     "皇帝ペンギンのオスは、卵を温めるためにどのような行動をとる？",
     "ペンギンの繁殖期には、オスがメスに贈るものは何？",
     "アデリーペンギンは繁殖のためにどのような場所を選ぶ？",
     "ペンギンの繁殖期は通常、どの季節に始まる？",
     "ペンギンのカップルは、どのくらいの期間一緒にいることが多い？",
     "ペンギンのオスは、メスを引き付けるために何をする？",
     "フンボルトペンギンはどのような繁殖地を好む？",
     "ペンギンの卵は、通常どのくらいで孵化する？",
     "ペンギンの赤ちゃんが最初に学ぶスキルは何？",
     "ペンギンの繁殖において、親鳥が卵を温める際に使う体の部位は何？",
     #捕食
     "ペンギンが主に捕食する餌は何？",
     "ペンギンはどのようにして餌を捕まえる？",
     "皇帝ペンギンが捕食する深さはどのくらい？",
     "ペンギンが水中で最高速度で泳ぐときの速さはどのくらい？",
     "ペンギンはどのようにして餌を見つける？",
     "ペンギンが捕食する際に利用する特殊な体の構造は何？",
     "ペンギンが一度に食べることができる魚の量はどのくらい？",
     "ペンギンはどの時間帯に最も活発に捕食活動を行う？",
     "ペンギンが捕食する魚の種類にはどれが含まれる？",
     "ペンギンの捕食行動に関する面白い事実は何？",
     #追加
     "ペンギンはどのようにして塩分を排出している？",
     "ペンギンの最速泳者はどの種類？",
     "ペンギンが食べる食事の量は、夏と冬でどのくらい違う？",
     "ペンギンが毎年同じ場所に戻る理由は何？"]

a = [#生息地
     "南極","北極","ニュージーランド","ガラパゴス諸島",
     "太平洋","インド洋","北大西洋","南極海",
     "氷の上","砂漠","熱帯雨林","温暖な海岸",
     "フンボルト海流","ゴルフストリーム","カリフォルニア海流","黒潮",
     "南アフリカ","オーストラリア","チリ","マダガスカル",
     "ニュージーランド","アルゼンチン","フィンランド","カナダ",
     "オーストラリア","フランス","日本","メキシコ",
     "南大西洋","地中海","北海","バルト海",
     "ニュージーランド","アイスランド","ノルウェー","南アフリカ",
     "北極","南極","南アメリカ","アフリカ",
     #身体構造
     "フリッパー","フェザー","パドル","ウィング",
     "板状","長くて細い","短くて太い","曲がりくねっている",
     "短くて丈夫","長くて柔軟","中空","軽量",
     "厚い皮下脂肪","薄い皮下脂肪","内臓脂肪","筋肉質",
     "保温のため","飛ぶため","水を吸収するため","装飾のため",
     "体の後方","体の中央","体の前方","体の下部",
     "密度が大きく重い","軽い","中空","柔軟性がある",
     "強いフリッパー","長い尾","大きな足","鋭いくちばし",
     "熱を逃がすために羽に覆われている","色が鮮やか","非常に長い","柔らかい",
     "他の鳥類よりも短い","伸縮自在","固定されている","非常に長い",
     #繁殖
     "卵を足の上に乗せて温める","卵を巣に置いて温める","卵を口で温める","卵を背中で温める",
     "石","魚","貝殻","海藻",
     "岩場","森林","砂漠","氷河",
     "春","夏","秋","冬",
     "一繁殖期だけ","一生涯","数年間","数週間",
     "鳴く","踊る","歌う","泳ぐ",
     "地面の穴","洞窟"," 木の上","水中",
     "2ヶ月","1週間","1ヶ月","3ヶ月",
     "鳴く","飛ぶ","歩く","泳ぐ",
     "足の上","腹部","胸部","翼",   
     #捕食
     "魚","海藻","水草","貝類",
     "くちばしで突く","足で蹴る","フリッパーで叩く"," 体を使って挟む",
     "300〜400m","100m未満","100〜200m","200〜300m",
     "30km/h以上","5km/h","10km/h","20km/h",
     "視覚","聴覚","嗅覚","触覚",
     "トゲトゲした喉","鋭い爪","長い舌","強靭な胃",
     "600g","90g","200g","１kg以上",
     "日中","夜明け","夕暮れ","夜間",
     "ニシン","サーモン","カツオ","マグロ",
     "群れで協力して捕食する","水中で息を止めて捕食する","餌を冷凍して保存する","餌を空中で捕まえる",
     #追加
     "くしゃみをして","汗をかいて","涙を流して","鼻水を出して",
     "ジェンツーペンギン","インペリアルペンギン","アデリーペンギン","マカロニペンギン",
     "夏は冬の３倍","夏は冬の２倍"," 夏は冬の４倍","夏は冬の５倍",
     "卵を産むため","休暇を取るため","パーティーを開くため","友達に会うため"]

explain = [#生息地
           "　皇帝ペンギンは、南極大陸とその沿岸の島々に生息しています。\n　彼らは特に南極大陸の厳しい冷環境に適応しており、世界で最も過酷な環境の一つである氷原で繁殖を行います。",
           "　ガラパゴスペンギンは、南米のエクアドルに属するガラパゴス諸島に生息しています。\n　このペンギンは赤道直下の熱帯地域に生息する唯一のペンギン種であり、特にフェルナンディナ島やイサベラ島で主に見られます。",
           "　アデリーペンギンは、南極の厳しい環境に適応しており、氷の上でも生活できる能力を持っていますが、繁殖地としては岩の多い地域を選ぶことが多いです。",
           "　フンボルトペンギンは、その名前が示す通り、フンボルト海流が流れる南アメリカの沿岸地域に生息しています。\n　主にチリの北部および中部、ペルー沿岸に分布しており、特にペルーのフォカ島からチリのアルガロッボまでの範囲で繁殖しています。",
           "　アフリカペンギンは、主にナミビア共和国と南アフリカ共和国の沿岸部に生息しています。\n　特に、南アフリカのケープ地方や、寒流のベンゲラ海流が影響を与える地域が繁殖地となっています。",
           "　フィヨルドランドクレストペンギンは、ニュージーランド南島のフィヨルドランド地方からスチュアート島にかけての地域に生息しています。",
           "　リトルペンギンは、オーストラリアとニュージーランドに最も多く生息しています。\n　特にオーストラリアのフィリップ島の「ペンギン・パレード」は世界的に有名で、多くのリトルペンギンが見られることで知られています。",
           "　マカロニペンギンは、亜南極と流氷帯の北の南極海域に最も多く生息しています。\n　また、繁殖期以外は渡りをし、まれに放浪個体が南アフリカやオーストラリアで発見されることもあります。",
           "　キガシラペンギンは、ニュージーランド特有の種です。\n　ニュージーランドの南島の東海岸とその周辺の島々に生息しており、ニュージーランドで最も有名なペンギンとされています。",
           "　南半球の赤道付近までがペンギンの生息地となっており、北半球にはほとんど生息していません。\n　その例外としてガラパゴスペンギンが赤道直下のガラパゴス諸島にわずかに北半球にはみ出して生息していることが知られています。",
           #身体構造
           "　ペンギンの翼は「フリッパー」と呼ばれています。\n　これは水中での泳ぎに特化した形状をしており、ペンギンが水中で驚異的なスピードで泳ぐのに役立っています。",
           "　フリッパーはボートのオールのような形をしており、水中での効率的な泳ぎに適しています。\n　上腕骨より先の骨が1枚の板のようになっており、各関節は可動域が非常に狭く、ほとんど固定されているような構造になっています。",
           "　ペンギンのフリッパーを支える骨は、他の鳥類と比べて短くて丈夫な特徴があります。\n　特に「上腕骨」は短くて強靭で、フリッパーを動かすための筋肉も非常に発達しています。",
           "　ペンギンの体は、寒冷な気候に適応するために厚い皮下脂肪で覆われています。\n　この皮下脂肪は、体温を保持するための絶縁体として機能し、ペンギンが極寒の環境でも生き延びることを可能にしています。",
           "　ペンギンの羽毛は、冷気を遮断し体を温める内側の羽毛と、水を切る外側の羽毛の二重構造になっており、保温効果を高めています。\n　水に濡れると羽毛同士が密接に結合して体を覆うため、皮膚を濡らすことなく、何時間も泳ぐことができます。",
           "　ペンギンの足は体の後ろ側に位置しています。足は実際には長く、大部分は皮下脂肪の下に隠れています。\n　立っているとき、足の骨は膝が屈曲した状態で固定されており、この特殊な構造は、水中での泳ぎを効率的にするために進化したものです。",
           "　ペンギンは飛ぶことができないため、その骨格は水中での泳ぎに特化して進化しています。\n　ペンギンの骨は他の鳥類とは異なり、密度が大きく重いです。これは水中での浮力を抑え、潜水しやすくするためです。",
           "　フリッパーは、水中での泳ぎに特化したひれ状に進化しています。\n　フリッパーは板状の骨が入っており、とても固く丈夫で、水の中で力強く羽ばたき、早く泳げるようになっています。",
           "　ペンギンのくちばしは、熱を逃がすために特別な構造を持っています。\n　アデリーペンギンのくちばしのつけ根は、熱を逃がさないように羽に覆われているという特徴があります。",
           "　ペンギンの首は他の鳥類と比べて短く見える特徴があります。\n　ペンギンの首は、実際には非常に柔軟で、水中での泳ぎや捕食時に役立っています。",
           #繁殖
           "　メスが卵を産んだ後、海へ栄養をつけに行く間、オスは約2か月間何も食べずに卵を温め続けます。\n　この間、オスは自らの足の上に卵をのせ、抱卵嚢（ほうらんのう）と呼ばれる皮の部分で覆いながら、立ったまま卵を温めます。",
           "　ペンギンの繁殖期には、オスはメスに巣材を贈ることがあります。\n　特に、ミナミイワトビペンギンのオスは、繁殖期にメスを引きつけるために、巣作りに必要な材料を集めることで、メスに対するアピールを行います。",
           "　アデリーペンギンは繁殖のために、南極大陸の海岸部や周辺の島々にある岩場を選びます。\n　これらの場所は、卵やヒナを冷たい雪解け水から守るために重要です。",
           "　ペンギンの繁殖期は、種類や生息地によって異なりますが、一般的には南半球の春から夏にかけて始まることが多いです。\n　例外の一つとして、皇帝ペンギンは南極でヒナが成長するのに最も適した秋から冬にかけて繁殖期を迎えます。",
           "　ペンギンのカップルは、繁殖期になると必ず自分のつがいと合流し、決まった1匹の相手のみとペアを組むといわれています。\n　それ以外の期間も一緒にいるかどうかは、種や個々の状況によります。",
           "　ペンギンは、仲間同士で呼び合ったり、求愛行動や繁殖行動のために鳴くといわれています。\n　特に、繁殖期になると、自分のなわばりをアピールするために「トランペット鳴き」と呼ばれる鳴き声を出します。",
           "　フンボルトペンギンは、「穴掘りペンギン」とも呼ばれ、地面に穴を掘るのが得意なペンギンです。\n　繁殖期になると、オスのフンボルトペンギンは地面に穴を掘り、その中に巣を作ります。",
           "　ペンギンの卵の孵化期間は種類によりますが、一般的には約２ヶ月です。\n　例えば、皇帝ペンギンの卵は、約65日前後で孵化します。オスは卵を温めつづけないとけないため、約２か月前後何も食べる事ができません。",
           "　ペンギンの赤ちゃんは、生まれてすぐに親の鳴き声を聞き分ける能力を学びます。\n　また、ペンギンの赤ちゃんは、親ペンギンが自分を見つけやすくするため、また他のペンギンとコミュニケーションを取るために自分自身も鳴くことを学びます。",
           "　ペンギンの親鳥が卵を温める際に使う体の部位は、足の上とお腹の下にある「抱卵蓑」と呼ばれる部分です。\n　この「抱卵蓑」は特にたぷたぷしたお肉の部分で、卵を包み込むようにして温めます。",
           #捕食
           "　ペンギンが主に捕食する餌は、海の中の生き物で、特に小魚やエビが一般的です。\n　具体的には、オキアミやヨコエビなどの甲殻類、ニシンやイワシのような小魚や中型の魚、イカやタコなどが餌になります。",
           "　ペンギンは海中でオキアミや魚を見つけると、その獲物に向かって素早く泳ぎ、くちばしでつかみます。\n　また、ペンギンは魚を食べる時必ず頭から丸のみにして食べるんです。",
           "　皇帝ペンギンは、水深300〜400mまで潜れるという驚くべき潜水能力を持っています。\n　彼らは最大で水深564メートルまで潜ることができ、その際の潜水時間は最長で27分36秒となっています。",
           "　ペンギンは水中で非常に速く泳ぐことができ、その最高速度は種類によりますが、例えば、南極周辺に生息するジェンツーペンギンは、最高時速35kmで水中を泳ぐことができます。",
           "　ペンギンは視覚を使って餌を見つけます。地上でも目が見えているのか気になりませんか？\n　実はペンギンの目の構造は、地上でも海の中でも適応しているようです。",
           "　ペンギンが捕食する際に利用する特殊な体の構造は、そのくちばしと喉です。ペンギンのくちばしは鋭く、獲物をつかむのに適しています。\n　また、喉には逆向きのトゲがあり、これにより獲物が逃げ出すのを防ぎます。",
           "　ペンギンが一度に食べることができる魚の量は、その種類や体重によりますが、体重3～4㎏のフンボルトペンギンは約600ｇ、体重2～3kgの小柄なミナミイワトビペンギンでも約300ｇ、10～16kgのキングペンギンだと約１kgも食べています。",
           "　ペンギンの捕食活動は、主に日中に行われます。彼らは視覚を主に使って餌を探すため、明るい時間帯に活動することが一般的です。\n　しかし、具体的な活動時間はペンギンの種類や生息地、季節などにより異なる可能性があります。",
           "　ペンギンが捕食する魚の種類には、ニシンやイワシなどの小型の魚が含まれます。\n　また、アジやマイワシ、シシャモ（カラフトシシャモ）なども食べます。",
           "　ペンギンは群れを作り、協力して捕食活動を行います。彼らは群れで海に飛び込み、安全を確認しながら餌を探します。\n　また、群れ全体で魚を追いかけ、弱ってきた魚を効率よく捕まえることがあります。",
           #追加
           "　ペンギンは海水を飲んでも大丈夫な特殊な腺を持っており、塩分を血液から取り除いてくしゃみで排出します。",
           "　ジェンツーペンギンは時速22マイル（約35.4キロメートル）で泳ぐことができる最速のペンギンです。",
           "　夏には活動的なペンギンは２日に約２ポンドの食事を摂りますが、冬にはその３分の１しか食べません。",
           "ペンギンは毎年同じ場所に戻り、そこで卵を産みます。"]

judge = ["正解！","不正解…", "時間切れ…"]
gen = ["生息地","身体構造","繁殖","捕食","すべて"]
p_s = ["１問ごとに正答・解説を表示","１問ごとに正答のみ表示","最後にまとめて正答・解説を表示","正答・解説を表示しない", "正答・解説を表示しない(連続して出題)"]
result = ["素晴らしい！君はペンギンマスターだ！","ペンギンマスターまであと一歩…！","結構ペンギンに詳しいね！","もっとペンギンについて調べてみよう！","ペンギンに興味を持ってくれたかな？"]

color = ["#1e99c8", "#1e9ebf", "#1e9fbe", "#1ea2b8",
         "#1ea6b1", "#1eaca8", "#1eaca7", "#1eafa2",
         "#1eb49a", "#1eba91", "#1eba90", "#1ebd8b",
         "#1ec283", "#1ec77a", "#1ec879", "#1ecb74",
         "#1ed06c", "#1ed563", "#35d85d", "#4edb57",
         "#67df51", "#80e24b", "#99e545", "#b2e93f",
         "#cbec39", "#e4f033", "#fdf32d", "#fdea2d",
         "#f9d32d", "#f5bc2d", "#f1a52d", "#ed8e2d",
         "#e9772d", "#e5602d", "#e1492d", "#de322d"]

#フォントテンプレート
f_14 = ("UD デジタル 教科書体 NP-R", 14)
f_18 = ("UD デジタル 教科書体 NP-R", 18)
f_20 = ("UD デジタル 教科書体 NP-R", 20)
f_22 = ("UD デジタル 教科書体 NP-R", 22)
f_24 = ("UD デジタル 教科書体 NP-R", 24)
f_20_b = ("UD デジタル 教科書体 NP-R", 20, "bold")
f_22_b = ("UD デジタル 教科書体 NP-R", 22, "bold")
f_24_b = ("UD デジタル 教科書体 NP-R", 24, "bold")
f_30_b = ("UD デジタル 教科書体 NP-R", 30, "bold")
f_55_b = ("UD デジタル 教科書体 NP-R", 55, "bold")

#フレーム
frame_line = tk.Frame(root, bg = "#e6f8fc")
frame_q = tk.Frame(root, bg = "#e6f8fc")
frame_r = tk.Frame(root, bg = "#e6f8fc")
frame_e = tk.Frame(root, bg = "#e6f8fc")
frame_0 = tk.Frame(root, bg = "#e6f8fc")
frame_1 = tk.Frame(root, bg = "#e6f8fc")
frame_2 = tk.Frame(root, bg = "#e6f8fc")
frame_3 = tk.Frame(frame_0, bg = "#e6f8fc")
frame_4 = tk.Frame(frame_0, bg = "#e6f8fc")
frame_5 = tk.Frame(root, bg = "#fff")
frame_6 = tk.Frame(frame_0, bg = "#e6f8fc")
frame_fal = tk.Frame(root, bg = "#fff")
frame_fal_1 = tk.Frame(frame_fal, bg = "#fff")
frame_fal_2 = tk.Frame(frame_fal, bg = "#fff")
frame_middle = tk.Frame(root, bg = "#e6f8fc")

#各ボタン
butH = tk.Button(root, text = "はじめる", font = f_24_b, width = 8, height = 1, bg = "light blue", foreground = "#0e1840", activebackground="#309db0", borderwidth="10", cursor = "hand2")
butO = tk.Button(frame_e, text = "O K", font = f_20_b, width = 6, height = 1, bg = "pink", foreground = "#380c0d", activebackground="#cf708b", borderwidth="10", cursor = "hand2")
butSkip = tk.Button(root, text = "skip", font = f_20_b, bg = "#fff", foreground = "#56a4b8", activebackground="#fff", activeforeground = "#136485", borderwidth="0", cursor = "hand2")
butTry = tk.Button(root, text = "▼", font = f_20_b, bg = "#fff", foreground = "#136485", activebackground="#fff", activeforeground = "#56a4b8", borderwidth="0", cursor = "hand2")
butYes = tk.Button(root, text = "はい", font = f_24_b, width = 6, height = 1, bg = "pink", foreground = "#380c0d", activebackground="#cf708b", borderwidth="10", cursor = "hand2")
butNo = tk.Button(root, text = "いいえ", font = f_24_b, width = 6, height = 1, bg = "light blue", foreground = "#0e1840", activebackground="#309db0", borderwidth="10", cursor = "hand2")
butS = tk.Button(root, text = "スタート", font = f_24_b, width = 8, height = 1, bg = "light blue", foreground = "#0e1840", activebackground="#309db0", borderwidth="10", cursor = "hand2")
butA = tk.Button(frame_1, font = f_22_b, width = 25, height = 1, bg="pink", foreground = "#380c0d", activebackground="#cf708b", borderwidth="10", cursor = "hand2")
butB = tk.Button(frame_1, font = f_22_b, width = 25, height = 1, bg="light blue", foreground = "#0e1840", activebackground="#309db0", borderwidth="10", cursor = "hand2")
butC = tk.Button(frame_2, font = f_22_b, width = 25, height = 1, bg="#ffc95e", foreground = "#381e01", activebackground="#db950b", borderwidth="10", cursor = "hand2")
butD = tk.Button(frame_2, font = f_22_b, width = 25, height = 1, bg="light green", foreground = "#073614", activebackground="#32a852", borderwidth="10", cursor = "hand2")
butN = tk.Button(root, text = "次の問題", font = f_24_b, width = 8, height = 1, bg = "light blue", foreground = "#0e1840", activebackground="#309db0", borderwidth="10", cursor = "hand2")
butR = tk.Button(root, text = "結果", font = f_24_b, width = 8, height = 1, bg = "light blue", foreground = "#0e1840", activebackground="#309db0", borderwidth="10", command = lambda:f_result(), cursor = "hand2")
butE = tk.Button(root, text = "正答・解説を見る(E)", font = f_24, height = 1, bg = "pink", foreground = "#380c0d", activebackground="#cf708b", borderwidth="10", cursor = "hand2")
butReset = tk.Button(root, text = "もう一度クイズする(R)", font = f_24, height = 1, bg = "pink", foreground = "#380c0d", activebackground="#cf708b", borderwidth="10", cursor = "hand2")
butHome = tk.Button(frame_r, text = "ホームに戻る(H)", font = f_24, height = 1, bg = "light blue", foreground = "#0e1840", activebackground="#309db0", borderwidth="10", cursor = "hand2")
butFin = tk.Button(frame_r, text = "終了(Enter)", font = f_24, height = 1, bg = "light gray", activebackground = "gray", borderwidth="10", command = lambda:f_end(), cursor = "hand2")
but_fal_a = tk.Button(frame_fal_1, text = "「A」or「１」", font = f_18, bg="pink", disabledforeground = "#380c0d", borderwidth="10", state = "disable")
but_fal_b = tk.Button(frame_fal_1, text = "「B」or「２」", font = f_18, bg="light blue", disabledforeground = "#0e1840", borderwidth="10", state = "disable")
but_fal_c = tk.Button(frame_fal_2, text = "「C」or「３」", font = f_18, bg="#ffc95e", disabledforeground = "#381e01", borderwidth="10", state = "disable")
but_fal_d = tk.Button(frame_fal_2, text = "「D」or「４」", font = f_18, bg="light green", disabledforeground = "#073614", borderwidth="10", state = "disable")

#キャンバス
canvas_bg = tk.Canvas(root, width = 1600, height = 1200, highlightthickness = 0)
canvas = tk.Canvas(root, width = 950, height = 200, background = "white", highlightthickness = 0)
canvas_2 = tk.Canvas(root, width = 950, height = 300, background = "white", highlightthickness = 0)
canvas_t = tk.Canvas(root, width = 100, height = 100, background = "#e6f8fc", highlightthickness = 0)
canvas_t.create_text(46, 46, font = f_24, fill = "brown", tag = "text_id")
canvas.propagate(False)
canvas_2.propagate(False)
canvas_img = tk.Canvas(root, width = 300, height = 300, background = "#e6f8fc", highlightthickness = 0)
canvas_img_f = tk.Canvas(frame_line, width = 300, height = 300, background = "#e6f8fc", highlightthickness = 0)
canvas_img_small = tk.Canvas(root, width = 100, height = 100, background = "#e6f8fc", highlightthickness = 0)
canvas_img_middle = tk.Canvas(root, width = 200, height = 200, background = "#e6f8fc", highlightthickness = 0)
canvas_middle = tk.Canvas(frame_middle, width = 300, height = 300, background = "#e6f8fc", highlightthickness = 0)

#画像
img_bg = tk.PhotoImage(file = "penguin_image/bg.png")
img_swim = tk.PhotoImage(file = "penguin_image/penguin_swim.png")
img_happy = tk.PhotoImage(file = "penguin_image/penguin_happy.png")
img_happy_middle = tk.PhotoImage(file = "penguin_image/penguin_happy_middle.png")
img_sad = tk.PhotoImage(file = "penguin_image/penguin_sad.png")
img_sad_middle = tk.PhotoImage(file = "penguin_image/penguin_sad_middle.png")
img_notice = tk.PhotoImage(file = "penguin_image/penguin_notice.png")
img_notice_middle = tk.PhotoImage(file = "penguin_image/penguin_notice_middle.png")
img_select_middle = tk.PhotoImage(file = "penguin_image/penguin_select_middle.png")
img_select_small = tk.PhotoImage(file = "penguin_image/penguin_select_small.png")
img_yes = tk.PhotoImage(file = "penguin_image/penguin_yes.png")
img_yes_middle = tk.PhotoImage(file = "penguin_image/penguin_yes_middle.png")
img_no = tk.PhotoImage(file = "penguin_image/penguin_no.png")
img_no_middle = tk.PhotoImage(file = "penguin_image/penguin_no_middle.png")
img_idea = tk.PhotoImage(file = "penguin_image/penguin_idea.png")
img_idea_middle = tk.PhotoImage(file = "penguin_image/penguin_idea_middle.png")
img_idea_small = tk.PhotoImage(file = "penguin_image/penguin_idea_small.png")
img_question = tk.PhotoImage(file = "penguin_image/penguin_question.png")
img_question_middle = tk.PhotoImage(file = "penguin_image/penguin_question_middle.png")
img_question_small_right = tk.PhotoImage(file = "penguin_image/penguin_question_small_right.png")
img_yell = tk.PhotoImage(file = "penguin_image/penguin_yell.png")
img_yell_middle = tk.PhotoImage(file = "penguin_image/penguin_yell_middle.png")
img_book_middle = tk.PhotoImage(file = "penguin_image/penguin_book_middle.png")
img_pc_middle = tk.PhotoImage(file = "penguin_image/penguin_pc_middle.png")
img_phone_middle = tk.PhotoImage(file = "penguin_image/penguin_phone_middle.png")
img_outline = tk.PhotoImage(file = "penguin_image/fukidasi.png")
img_outline_2 = tk.PhotoImage(file = "penguin_image/fukidasi_2.png")
img_outline_3 = tk.PhotoImage(file = "penguin_image/fukidasi_3.png")
canvas_img.create_image(150, 150, tag = "images")
canvas_img_small.create_image(50, 50, tag = "small")
canvas_img_middle.create_image(100, 100, tag = "middle")
canvas_middle.create_image(125, 150, tag = "mid")
canvas_img_f.create_image(150, 150, tag = "images_f")
canvas_bg.create_image(800, 600, image = img_bg)
canvas_bg.create_text(800, 550, font = f_55_b, text = "ペンギンクイズ", fill = "white", tag = "title")

#スクロールバー
bar_y = tk.Scrollbar(canvas, orient = tk.VERTICAL, width = 25, cursor = "hand2", repeatdelay = 2000, repeatinterval=100)
bar_y_2 = tk.Scrollbar(canvas_2, orient = tk.VERTICAL, width = 25, cursor = "hand2", repeatdelay = 2000, repeatinterval=100)

#スピンボックス
sv_2 = tk.StringVar()

def CharLim(BeforeWord,AfterWord):
    return ((AfterWord.isdecimal())and(len(AfterWord) < 4)) or (len(AfterWord)==0)

spin_list = list(range(10,61,5))
spin_list.append("なし")
spin_list.append(3)
spin_list.append(5)
spin = tk.Spinbox(frame_6, values = spin_list, font = f_18, bg = "white", bd = 0.5, buttonbackground = "light blue", width = 5, cursor = "ibeam", takefocus = True, buttoncursor = "hand2", wrap = True, relief = tk.SOLID, command = lambda:f_spin(), textvariable = sv_2, justify = tk.CENTER)

def f_spin() :
    global vc
    if spin.get() == "なし" :
        spin["state"] = "readonly"
    else :
        vc = (spin.register(CharLim),"%s","%P")
        spin.configure(validate = "key", vcmd = vc)
        spin["state"] = "normal"
        if int(spin.get()) > 180 :
            butS["state"] = "disable"
        else :
            butS["state"] = "normal"
f_spin()


#ラベル
lab_wel = tk.Label(frame_middle, compound = tk.CENTER, font = f_24, fg = "#1b8094", bg = "#e6f8fc", width = 680, image = img_outline_3)
lab_wel_2 = tk.Label(root, font = f_24, fg = "#1b8094", bg = "#fff")
lab_g = tk.Label(frame_3, text = "出題分野", font = f_20_b, foreground = "#1b8094", bg = "#e6f8fc")
lab_d = tk.Label(frame_4, text = "出題形式", font = f_20_b, foreground = "#1b8094", bg = "#e6f8fc")
lab_l = tk.Label(frame_6, text = "制限時間（秒）", font = f_20_b, foreground = "#1b8094", bg = "#e6f8fc")
lab_y = tk.Label(root, font = f_20, foreground = "#1b8094", bg = "#e6f8fc")
lab_num = tk.Label(frame_q, font = f_30_b, foreground = "#1b8094", bg = "#e6f8fc")
lab_q = tk.Label(frame_q, font = f_24, bg = "#e6f8fc")
lab_j = tk.Label(frame_q, font = f_24_b, bg = "#e6f8fc")
lab_T = tk.Label(frame_5, text = "【正答】", font = f_24, bg = "#fff")
lab_t = tk.Label(frame_5, font = f_24, bg = "#fff")
lab_r = tk.Label(root, font = f_24, fg = "#1b8094", bg = "#e6f8fc")
lab_s = tk.Label(root, text = "結果を見てみよう！", font = f_24, bg = "#e6f8fc")
lab_c = tk.Label(root, compound = tk.CENTER, font = f_24, fg = "#0e1840", bg = "#e6f8fc", image = img_outline_2)
lab_e = tk.Label(root, text = "【正答・解説】", fg = "#1b8094", font = f_24, bg = "#e6f8fc")
lab_b = tk.Label(root, text = "また来てね！", fg = "#1b8094", font = f_55_b, bg = "#e6f8fc")
lab_up = tk.Label(root, compound = tk.RIGHT, text = "　　　　　　　　　    時間切れ　　　", font = f_30_b, fg = "red", bg = "white", width = 2000, height = 360, image = img_notice)
lab_n = tk.Label(frame_line, compound = tk.CENTER, font = f_24_b, foreground = "#1b8094", bg = "#e6f8fc", image = img_outline)
lab_alert = tk.Label(frame_6, text = "１以上の数値を入力、もしくは\n「なし」を選択してください", font = f_14, fg = "#e6f8fc", bg = "#e6f8fc")

#テキストボックス
ent = tk.Entry(frame_e, font = f_18, width = 30, bg = "white", justify = tk.CENTER, textvariable = sv)
ent.focus_set()

#チェックボックス
check_g_1 = tk.Radiobutton(frame_3, value=1, variable=val_1, text = gen[0], font = f_18, bg = "#e6f8fc", selectcolor = "light blue", activebackground = "#e6f8fc",activeforeground = "#1b8094", cursor = "hand2")
check_g_2 = tk.Radiobutton(frame_3, value=2, variable=val_1, text = gen[1], font = f_18, bg = "#e6f8fc", selectcolor = "light blue", activebackground = "#e6f8fc",activeforeground = "#1b8094", cursor = "hand2")
check_g_3 = tk.Radiobutton(frame_3, value=3, variable=val_1, text = gen[2], font = f_18, bg = "#e6f8fc", selectcolor = "light blue", activebackground = "#e6f8fc",activeforeground = "#1b8094", cursor = "hand2")
check_g_4 = tk.Radiobutton(frame_3, value=4, variable=val_1, text = gen[3], font = f_18, bg = "#e6f8fc", selectcolor = "light blue", activebackground = "#e6f8fc",activeforeground = "#1b8094", cursor = "hand2")
check_g_5 = tk.Radiobutton(frame_3, value=5, variable=val_1, text = gen[4], font = f_18, bg = "#e6f8fc", selectcolor = "light blue", activebackground = "#e6f8fc",activeforeground = "#1b8094", cursor = "hand2")
check_d_1 = tk.Radiobutton(frame_4, value=1, variable=val_2, text = p_s[0], font = f_18, bg = "#e6f8fc", selectcolor = "light blue", activebackground = "#e6f8fc",activeforeground = "#1b8094", cursor = "hand2")
check_d_2 = tk.Radiobutton(frame_4, value=2, variable=val_2, text = p_s[1], font = f_18, bg = "#e6f8fc", selectcolor = "light blue", activebackground = "#e6f8fc",activeforeground = "#1b8094", cursor = "hand2")
check_d_3 = tk.Radiobutton(frame_4, value=3, variable=val_2, text = p_s[2], font = f_18, bg = "#e6f8fc", selectcolor = "light blue", activebackground = "#e6f8fc",activeforeground = "#1b8094", cursor = "hand2")
check_d_4 = tk.Radiobutton(frame_4, value=4, variable=val_2, text = p_s[3], font = f_18, bg = "#e6f8fc", selectcolor = "light blue", activebackground = "#e6f8fc",activeforeground = "#1b8094", cursor = "hand2")
check_d_5 = tk.Radiobutton(frame_4, value=5, variable=val_2, text = p_s[4], font = f_18, bg = "#e6f8fc", selectcolor = "light blue", activebackground = "#e6f8fc",activeforeground = "#1b8094", cursor = "hand2")
val_1.set(5)
val_2.set(1)


#ボタン押下演出
def f_effect(but, btn) :
    but["state"] = "normal"
    btn

#バインド解除
def f_none(event) :
    pass


#初期状態
def key_ex(event) :
    butE["state"] = "active"
    root.after(200, lambda:f_effect(butE, f_explain()))

def key_re(event) :
    butReset["state"] = "active"
    root.after(200, lambda:f_effect(butReset, f_return()))

def key_home(event) :
    butHome["state"] = "active"
    root.after(200, lambda:f_effect(butHome, f_home()))
    
id_home = root.bind("Key-h", key_home)
id_ex = root.bind("<Key-e>", key_ex)
id_re = root.bind("<Key-r>", key_re)

def f_set() :
    global h, i, q_r, w, x, y, z, qu, an, ex, num, c, rad, sx, sy, name, name_id, nam, name_list
    h, i, q_r, w, x, y, z, rad = 0, 1, 0, 0, 0, 0, 0, 0
    sx, sy = 1550, 1050
    name = list("あなたのお名前は？")
    name_id = None
    root.unbind("<Key-e>", id_ex)
    root.unbind("<Key-r>", id_re)
    root.unbind("<Key-h>", id_home)
    nam, name_list = 0, name[0]
    qu = list(range(11))
    an = list(range(11))
    ex = list(range(11))
    num = list(range(44))
    lab_r.pack_forget()
    lab_c.pack_forget()
    lab_e.pack_forget()
    butE.pack_forget()
    butReset.pack_forget()
    frame_r.pack_forget()
    canvas_img_middle.place_forget()
    canvas_img_small.place_forget()
    canvas_2.pack_forget()
    canvas_2.delete("all")


#スタート画面
def f_swim() :
    global sx, sy
    canvas_bg.delete("swim")
    canvas_bg.create_image(sx, sy, image = img_swim, tag = "swim")
    canvas_bg.tag_raise("title")
    if sx > 0 :
        sx -= 2
        sy -= 1
    else :
        sx, sy = 1550, 1050
    swim_id = root.after(10, lambda:f_swim())

def f_start() :
    global key_h
    canvas_bg.place(relx = 0.5, rely = 0.5, anchor = tk.CENTER)
    butH["command"] = lambda:f_name()
    butH.place(relx = 0.42, rely = 0.55)
    butH.tkraise()
    f_swim()
    key_h = root.bind("<Return>", key_start)

def key_start(event) :
    butH["state"] = "active"
    root.after(200, lambda:f_effect(butH, f_name()))


#名前入力画面
def f_empty() :
    global nam, name_list, name_id
    lab_n["text"] = name_list + "　" * (8 - nam) + "\n"
    if nam < 8 :
        name_id = root.after(80, lambda:f_empty())
        nam += 1
        name_list += name[nam]
    else :
        lab_n["text"] = name_list + "\n"

def f_name() :
    root.unbind("<Return>", key_h)
    canvas_bg.place_forget()
    butH.place_forget()
    canvas_img.place_forget()
    ent["state"] = "normal"
    butO["command"] = lambda:f_welcome()
    sv.trace_add("write", lambda name, index, mode, sv = sv:up_but(sv, butO))
    up_but(sv, butO)
    canvas_img_f.itemconfig("images_f", image = img_question)
    frame_line.place(relx = 0.25, rely = 0.04)
    frame_e.place(relx = 0.3, rely = 0.52)
    lab_n.pack(padx = 30, pady = 100, side = tk.LEFT)
    canvas_img_f.pack(side = tk.LEFT)
    ent.pack(ipady = 8)
    butO.pack(pady = 30)
    f_empty()

def key_name(event) :
    butO["state"] = "active"
    root.after(200, lambda:f_effect(butO, f_welcome()))


#「ОＫ」ボタン
def up_but(sv, butO):
    global key_n
    if sv.get() == "" :
        butO["state"] = "disable"
        butO["bg"] = "#e8cfd2"
    else :
        key_n = root.bind("<Return>", key_name)
        butO["state"] = "normal"
        butO["bg"] = "pink"

#「スタート」ボタン
def f_S() :
    if spin.get() == "" or spin.get() == "0" :
        lab_alert["fg"] = "red"
    else :
        lab_alert["fg"] = "#e6f8fc"
        quest()


#説明画面
def conv(lab, con, cone, con_list) :
    lab["text"] = con_list + "　" * (len(cone) - 1 - con) + "　" + "\n"
    if con < len(cone) - 1 :
        con_id = root.after(50, lambda:conv(lab, con, cone, con_list))
        con += 1
        con_list += cone[con]
    else :
        lab["text"] = con_list + "　" + "\n"

wel = 0
def f_welcome() :
    global try_id, key_skip, you, lab_wel, wel, pa_0, wel_list_0, pa_1, wel_list_1, pa_2, wel_list_2, pa_3, wel_list_3, pa_4, wel_list_4, pa_5, wel_list_5, pa_6, wel_list_6, pa_7, wel_list_7, pa_8, wel_list_8, pa_9, wel_list_9, pa_10, wel_list_10
    root.after_cancel(name_id)
    root.unbind("<Return>", key_n)
    you = ent.get()
    ent["state"] = "disable"
    frame_line.place_forget()
    frame_e.place_forget()
    canvas_img.place_forget()
    pa = [ f"ようこそ、{you}さん！", "クイズの説明を聞く？", "出題分野・出題形式・制限時間を選んで", "早速クイズを始めよう！", "このクイズではペンギンに関する問題が",
           "ランダムに１０問出題されるよ！", "４つの選択肢の中から答えを選んでね♪", "それぞれの選択肢は下の図のように", "キーに対応しているよ",
           "制限時間は１問ごとだから注意してね！", "説明は以上だよ！"]
    pa_0, pa_1, pa_2, pa_3, pa_4, pa_5, pa_6, pa_7, pa_8, pa_9, pa_10 = list(pa[0]), list(pa[1]), list(pa[2]), list(pa[3]), list(pa[4]), list(pa[5]), list(pa[6]), list(pa[7]), list(pa[8]), list(pa[9]), list(pa[10])
    wel_list_0, wel_list_1, wel_list_2, wel_list_3, wel_list_4, wel_list_5, wel_list_6, wel_list_7, wel_list_8, wel_list_9, wel_list_10 = pa_0[0], pa_1[0], pa_2[0], pa_3[0], pa_4[0], pa_5[0], pa_6[0], pa_7[0], pa_8[0], pa_9[0], pa_10[0]
    butSkip["command"] = lambda:f_choice()
    key_skip = root.bind("<Key-s>", f_skip)
    lab_wel_2["text"] = ""
    canvas_middle.itemconfig("mid", image = img_happy)
    frame_middle.place(relx = 0.135, rely = 0.2)
    lab_wel.pack(side = tk.LEFT, anchor = tk.NW)
    canvas_middle.pack(side = tk.LEFT)
    lab_wel.lower()
    lab_wel_2.place(relx = 0.2, rely = 0.375)
    butSkip.place(relx = 0.16, rely = 0.23)
    try_id = root.after(500, lambda:f_try(fx))
    conv(lab_wel, wel, pa_0, wel_list_0)
    butTry["command"] = lambda:f_ex()

def f_skip(event) :
    butSkip["state"] = "active"
    root.after(200, lambda:f_effect(butSkip, f_choice()))

def f_pic() :
    frame_fal.place(relx = 0.25, rely = 0.6)
    frame_fal.tkraise()
    frame_fal_1.pack(pady = 10)
    frame_fal_2.pack(pady = 10)
    but_fal_a.pack(padx = 20, side = tk.LEFT)
    but_fal_b.pack(padx = 20, side = tk.LEFT)
    but_fal_c.pack(padx = 20, side = tk.LEFT)
    but_fal_d.pack(padx = 20, side = tk.LEFT)

def but_yes(event) :
    butYes["state"] = "active"
    root.after(200, lambda:f_effect(butYes, f_yes()))

def but_no(event) :
    butNo["state"] = "active"
    root.after(200, lambda:f_effect(butNo, f_no()))

def f_exbut() :
    global id_yes, id_no
    id_yes = root.bind("<Left>", but_yes)
    id_no = root.bind("<Right>", but_no)
    butYes["command"] = lambda:f_yes()
    butNo["command"] = lambda:f_no()
    butYes.place(relx = 0.3, rely = 0.6)
    butNo.place(relx = 0.5, rely = 0.6)

def f_try(fn) :
    global key_w
    key_w = root.bind("<Return>", fn)
    butTry.place(x = 748, y = 265)
    butTry.tkraise()

def f_ex() :
    root.unbind("<Return>", key_w)
    butTry.place_forget()
    lab_wel_2["text"] = ""
    canvas_middle.itemconfig("mid", image = img_question)
    conv(lab_wel, wel, pa_1, wel_list_1)
    root.after(500, lambda:f_exbut())

def f_ex_2() :
    global try_id
    root.unbind("<Return>", key_w)
    butTry.place_forget()
    lab_wel_2["text"] = ""
    canvas_middle.itemconfig("mid", image = img_notice)
    conv(lab_wel, wel, pa_6, wel_list_6)
    butTry["command"] = lambda:f_ex_3()
    try_id = root.after(1000, lambda:f_try(fx_2))

def f_ex_3() :
    global try_id
    root.unbind("<Return>", key_w)
    butTry.place_forget()
    lab_wel_2["text"] = ""
    lab_wel_2.place(relx = 0.275, rely = 0.375)
    canvas_middle.itemconfig("mid", image = img_idea)
    conv(lab_wel, wel, pa_7, wel_list_7)
    root.after(1000, lambda:conv(lab_wel_2, wel, pa_8, wel_list_8))
    butTry["command"] = lambda:f_ex_4()
    try_id = root.after(1800, lambda:f_try(fx_3))
    f_pic()

def f_ex_4() :
    global try_id
    root.unbind("<Return>", key_w)
    frame_fal.place_forget()
    butTry.place_forget()
    lab_wel_2["text"] = ""
    conv(lab_wel, wel, pa_9, wel_list_9)
    butTry["command"] = lambda:f_ex_5()
    try_id = root.after(1000, lambda:f_try(fx_4))

def f_ex_5() :
    global try_id
    root.unbind("<Return>", key_w)
    butTry.place_forget()
    lab_wel_2["text"] = ""
    canvas_middle.itemconfig("mid", image = img_notice)
    conv(lab_wel, wel, pa_10, wel_list_10)
    butTry["command"] = lambda:f_ex_6()
    try_id = root.after(500, lambda:f_try(fx_5))

def f_ex_6() :
    global try_id
    root.unbind("<Return>", key_w)
    butTry.place_forget()
    lab_wel_2["text"] = ""
    lab_wel_2.place(relx = 0.27, rely = 0.375)
    canvas_middle.itemconfig("mid", image = img_yell)
    conv(lab_wel, wel, pa_2, wel_list_2)
    root.after(1100, lambda:conv(lab_wel_2, wel, pa_3, wel_list_3))
    butTry["command"] = lambda:f_choice()
    try_id = root.after(1800, lambda:f_try(fx_6))

def f_no() :
    global try_id
    root.unbind("<Left>", id_yes)
    root.unbind("<Right>", id_no)
    butYes.place_forget()
    butNo.place_forget()
    lab_wel_2.place(relx = 0.27, rely = 0.375)
    canvas_middle.itemconfig("mid", image = img_yell)
    conv(lab_wel, wel, pa_2, wel_list_2)
    root.after(1100, lambda:conv(lab_wel_2, wel, pa_3, wel_list_3))
    butTry["command"] = lambda:f_choice()
    try_id = root.after(1800, lambda:f_try(fx_6))

def f_yes() :
    global try_id
    root.unbind("<Left>", id_yes)
    root.unbind("<Right>", id_no)
    butYes.place_forget()
    butNo.place_forget()
    canvas_middle.itemconfig("mid", image = img_notice)
    conv(lab_wel, wel, pa_4, wel_list_4)
    root.after(1000, lambda:conv(lab_wel_2, wel, pa_5, wel_list_5))
    butTry["command"] = lambda:f_ex_2()
    try_id = root.after(2000, lambda:f_try(fx_2))

def fx(event) :
    butTry["state"] = "active"
    root.after(200, lambda:f_effect(butTry, f_ex()))

def fx_2(event) :
    butTry["state"] = "active"
    root.after(200, lambda:f_effect(butTry, f_ex_3()))

def fx_3(event) :
    butTry["state"] = "active"
    root.after(200, lambda:f_effect(butTry, f_ex_4()))

def fx_4(event) :
    butTry["state"] = "active"
    root.after(200, lambda:f_effect(butTry, f_ex_5()))

def fx_5(event) :
    butTry["state"] = "active"
    root.after(200, lambda:f_effect(butTry, f_ex_6()))

def fx_6(event) :
    butTry["state"] = "active"
    root.after(200, lambda:f_effect(butTry, f_choice()))
    

#分野・形式選択画面
def f_choice() :
    global time_y, key_s
    root.after_cancel(try_id)
    root.bind("<Key-s>", f_none)
    frame_middle.place_forget()
    frame_fal.place_forget()
    lab_wel_2.place_forget()
    butSkip.place_forget()
    butTry.place_forget()
    butYes.place_forget()
    butNo.place_forget()
    butS["command"] = lambda:f_S()
    lab_y["text"] = f"ようこそ、{you}さん！\n出題分野・出題形式・制限時間を選択してね"
    lab_y.pack(pady = 50)
    frame_0.pack()
    frame_3.pack(side = tk.LEFT, padx = 100)
    frame_4.pack(side = tk.LEFT)
    frame_6.pack(side = tk.LEFT)
    lab_g.pack(pady = 10)
    lab_d.pack(padx = 120, pady = 10, anchor = tk.W)
    check_g_1.pack(anchor = tk.W)
    check_g_2.pack(anchor = tk.W)
    check_g_3.pack(anchor = tk.W)
    check_g_4.pack(anchor = tk.W)
    check_g_5.pack(anchor = tk.W)
    check_d_1.pack(anchor = tk.W)
    check_d_2.pack(anchor = tk.W)
    check_d_3.pack(anchor = tk.W)
    check_d_4.pack(anchor = tk.W)
    check_d_5.pack(anchor = tk.W)
    lab_l.pack()
    spin["state"] = "normal"
    spin.pack(pady = 60)
    lab_alert.pack()
    butS.pack(pady = 25)
    canvas_img_small.itemconfig("small", image = img_select_small)
    canvas_img_small.place(relx = 0.8, rely = 0.1)
    g = val_1.get()
    d = val_2.get()
    time = spin.get()
    key_s = root.bind("<Return>", key_select)
    if time == "なし" :
        time_y = 0
    else :
        time_y = 1
    return g, d

def key_select(event) :
    butS["state"] = "active"
    root.after(200, lambda:f_effect(butS, f_S()))


#ジャンル選択        
def f_genre(g) :
    v = g * 10
    c = list(range(v - 10, v ))
    return c


#選択肢ランダム
def f_select(l, m, n, o) :
    while True :
        a_r = r.randint(l,l+3)
        if a_r == m or a_r == n or a_r == o :
            continue
        else :
            break
    return a_r


#時間制限
over = 100
after_id = None
text_id = None
canvas_t.create_arc(14, 10, 80, 80, start = 90, tag = "circle_id")
rug, ten, ints = 1, 0, 0

def f_circle() :
    global rad, ten, ints, after_id_2
    canvas_t.itemconfig("circle_id",  extent = -rad, fill = color[ints], outline = color[ints])
    canvas_t.lower("circle_id")
    rad += 5
    ten += 0.5
    ints = int(ten)
    after_id_2 = root.after(rug, lambda:f_circle())

def f_stop() :
    global after_id, after_id_2, rad
    rad = 1
    if time_y == 1 :
        root.after_cancel(after_id)
        root.after_cancel(after_id_2)
    else :
        pass
    root.bind("<Key-a>", f_none)
    root.bind("<Key-1>", f_none)
    root.bind("<Key-b>", f_none)
    root.bind("<Key-2>", f_none)
    root.bind("<Key-c>", f_none)
    root.bind("<Key-3>", f_none)
    root.bind("<Key-d>", f_none)
    root.bind("<Key-4>", f_none)

def f_over() :
    lab_up.place_forget()
    if d == 5 :
        frame_1.pack_forget()
        frame_2.pack_forget()
        f_stop()
        quest()
    else :
        f_judge(over)
        butN.pack(pady= 30)

def f_over_l() :
    f_judge(over)
    btn_5()

def f_time() :
    global time, after_id, text_id
    if time > 1 :
        time -=  1
        canvas_t.itemconfig("text_id", text = time)
        after_id = root.after(1000, lambda:f_time())
    else :
        f_stop()
        canvas_t.place_forget()
        canvas_img_small.place_forget()
        lab_up.place(relx = 0.5, rely = 0.55, anchor = tk.CENTER)
        root.after(1500, lambda:f_over())


def f_time_l() :
    global time, after_id, text_id
    if time > 1 :
        time -=  1
        canvas_t.itemconfig("text_id", text = time)
        after_id = root.after(1000, lambda:f_time_l())
    else :
        f_stop()
        canvas_t.place_forget()
        canvas_img_small.place_forget()
        lab_up.place(relx = 0.5, rely = 0.55, anchor = tk.CENTER)
        root.after(1500, lambda:f_over_l())


#問題表示画面
def quest() :
    global i, g, d, c, time, rug, ten, ints
    g, d = f_choice()
    if g == 5 :
        c = list(range(0,44))
    else :
        c = f_genre(g)
    root.unbind("<Return>", key_s)
    spin["state"] = "disable"
    lab_y.pack_forget()
    frame_0.pack_forget()
    butS.pack_forget()
    lab_j.pack_forget()
    canvas.pack_forget()
    canvas_img.place_forget()
    canvas_img_middle.place_forget()
    bar_y.pack_forget()
    frame_q.pack_forget()
    frame_5.pack_forget()
    butN.pack_forget()
    if i < 11 :
        global q_r, l, w, x, y, z
        q_r = int(r.choice(c))
        l = int(len(a) / len(q) * q_r)
        w = f_select(l, -1,-1,-1)
        x = f_select(l, w,w,w)
        y = f_select(l, w,x,x)
        z = f_select(l, w,x,y)
        lab_num["text"] = f"第{i}問"
        lab_q["text"] = q[q_r]
        butA["text"] = a[w]
        butB["text"] = a[x]
        butC["text"] = a[y]
        butD["text"] = a[z]
        if num[q_r] == "X" :
            quest()
        else :
            if i == 10 :
                lab_r["text"] = "≪クイズ終了≫ "
                butA["command"] = lambda:btn_a_r()
                butB["command"] = lambda:btn_b_r()
                butC["command"] = lambda:btn_c_r()
                butD["command"] = lambda:btn_d_r()
                root.bind("<Key-a>", key_a_1)
                root.bind("<Key-1>", key_a_1)
                root.bind("<Key-b>", key_b_1)
                root.bind("<Key-2>", key_b_1)
                root.bind("<Key-c>", key_c_1)
                root.bind("<Key-3>", key_c_1)
                root.bind("<Key-d>", key_d_1)
                root.bind("<Key-4>", key_d_1)
                if time_y == 1 :
                    time = int(spin.get()) + 1
                    rug = int((time - 1) / 72 * 1000)
                    ten, ints = 0, 0
                    canvas_t.place(x = 900, y = 50)
                    f_circle()
                    f_time_l()
                else :
                    pass
            else :
                if time_y == 1 :
                    time = int(spin.get()) + 1
                    rug = int((time - 1) / 72 * 1000)
                    ten, ints = 0, 0
                    canvas_t.place(x = 900, y = 50)
                    f_circle()
                    f_time()
                else :
                    pass
                if d == 5 :
                    butA["command"] = lambda:btn_a_5()
                    butB["command"] = lambda:btn_b_5()
                    butC["command"] = lambda:btn_c_5()
                    butD["command"] = lambda:btn_d_5()
                    root.bind("<Key-a>", key_a_2)
                    root.bind("<Key-1>", key_a_2)
                    root.bind("<Key-b>", key_b_2)
                    root.bind("<Key-2>", key_b_2)
                    root.bind("<Key-c>", key_c_2)
                    root.bind("<Key-3>", key_c_2)
                    root.bind("<Key-d>", key_d_2)
                    root.bind("<Key-4>", key_d_2)
                else :
                    butA["command"] = lambda:btn_a_n()
                    butB["command"] = lambda:btn_b_n()
                    butC["command"] = lambda:btn_c_n()
                    butD["command"] = lambda:btn_d_n()
                    root.bind("<Key-a>", key_a_3)
                    root.bind("<Key-1>", key_a_3)
                    root.bind("<Key-b>", key_b_3)
                    root.bind("<Key-2>", key_b_3)
                    root.bind("<Key-c>", key_c_3)
                    root.bind("<Key-3>", key_c_3)
                    root.bind("<Key-d>", key_d_3)
                    root.bind("<Key-4>", key_d_3)
            frame_q.pack(pady = 60)
            lab_num.pack(pady = 20)
            lab_q.pack(pady = 20)
            frame_1.pack(pady = 15)
            frame_2.pack(pady = 15)
            butA.pack(side = tk.LEFT, padx = 15)
            butB.pack(side = tk.LEFT, padx = 15)
            butC.pack(side = tk.LEFT, padx = 15)
            butD.pack(side = tk.LEFT, padx = 15)
            canvas_img_small.itemconfig("small", image = img_question_small_right)
            canvas_img_small.place(x = 300, y = 50)
            num[q_r] = "X"
            qu[i] = q[q_r]
            an[i] = a[l]
            ex[i] = explain[q_r]
            i += 1
    else :
        f_over_l()

def key_a_1(event) :
    butA["state"] = "active"
    root.after(200, lambda:f_effect(butA, btn_a_r()))

def key_b_1(event) :
    butB["state"] = "active"
    root.after(200, lambda:f_effect(butB, btn_b_r()))

def key_c_1(event) :
    butC["state"] = "active"
    root.after(200, lambda:f_effect(butC, btn_c_r()))

def key_d_1(event) :
    butD["state"] = "active"
    root.after(200, lambda:f_effect(butD, btn_d_r()))

def key_a_2(event) :
    butA["state"] = "active"
    root.after(200, lambda:f_effect(butA, btn_a_5()))

def key_b_2(event) :
    butB["state"] = "active"
    root.after(200, lambda:f_effect(butB, btn_b_5()))

def key_c_2(event) :
    butC["state"] = "active"
    root.after(200, lambda:f_effect(butC, btn_c_5()))

def key_d_2(event) :
    butD["state"] = "active"
    root.after(200, lambda:f_effect(butD, btn_d_5()))

def key_a_3(event) :
    butA["state"] = "active"
    root.after(200, lambda:f_effect(butA, btn_a_n()))

def key_b_3(event) :
    butB["state"] = "active"
    root.after(200, lambda:f_effect(butB, btn_b_n()))

def key_c_3(event) :
    butC["state"] = "active"
    root.after(200, lambda:f_effect(butC, btn_c_n()))

def key_d_3(event) :
    butD["state"] = "active"
    root.after(200, lambda:f_effect(butD, btn_d_n()))


#正誤判定画面
def f_judge(n):
    global h, rad
    f_stop()
    canvas_t.place_forget()
    canvas_img_small.place_forget()
    lab_q.pack_forget()
    frame_1.pack_forget()
    frame_2.pack_forget()
    root.bind("<Key-a>", f_none)
    root.bind("<Key-1>", f_none)
    root.bind("<Key-b>", f_none)
    root.bind("<Key-2>", f_none)
    root.bind("<Key-c>", f_none)
    root.bind("<Key-3>", f_none)
    root.bind("<Key-d>", f_none)
    root.bind("<Key-4>", f_none)
    if n == over :
        lab_j["fg"] = "#f02247"
        j = 2
        canvas_img.itemconfig("images", image = img_sad)
        canvas_img_middle.itemconfig("middle", image = img_sad_middle)
    elif n == l :
        lab_j["fg"] = "#f02247"
        j = 0
        h += 1
        canvas_img.itemconfig("images", image = img_yes)
        canvas_img_middle.itemconfig("middle", image = img_yes_middle)
    else :
        lab_j["fg"] = "#0e1840"
        j = 1
        canvas_img.itemconfig("images", image = img_no)
        canvas_img_middle.itemconfig("middle", image = img_no_middle)
    lab_j["text"] = judge[j]
    lab_t["text"] = a[l]
    butN["command"] = lambda:f_next()
    root.bind("<Return>", key_next)
    canvas.create_text(135, 40, text = a[l], font = f_20, anchor = tk.W)
    canvas.create_text(130, 75, text = explain[q_r], font = f_20, width = 780, anchor = tk.NW)
    canvas.create_text(70, 40, text = "【正答】", font = f_20)
    canvas.create_text(70, 90, text = "【解説】", font = f_20)
    lab_j.pack()
    if d == 1 :
        canvas.pack()
        canvas_img_middle.place(relx = 0.6, rely = 0.05)
        bar_y.pack(side = tk.RIGHT, fill = tk.Y)
        bar_y.config(command = canvas.yview)
        canvas.config(yscrollcommand = bar_y.set)
        canvas.config(scrollregion = (0, 0, 0, 250))
        canvas.yview_moveto(0)
    elif d == 2 :
        canvas_img_middle.place(x = 800, y = 350)
        frame_5["bg"] = "#e6f8fc"
        lab_T["bg"] = "#e6f8fc"
        lab_t["bg"] = "#e6f8fc"
        frame_5.pack(pady = 20)
        lab_T.pack(side = tk.LEFT)
        lab_t.pack(side = tk.LEFT)
    elif d == 5 :
        pass
    else :
        canvas_img.place(relx = 0.6, rely = 0.2)

def key_next(event) :
    butN["state"] = "active"
    root.after(200, lambda:f_effect(butN, f_next()))


#次の問題ボタン
def f_next() :
    canvas.delete("all")
    quest()


#１～９問目までの選択ボタン
def btn_a_n() :
    f_judge(w)
    butN.pack(pady= 30)

def btn_b_n() :
    f_judge(x)
    butN.pack(pady= 30)

def btn_c_n() :
    f_judge(y)
    butN.pack(pady= 30)

def btn_d_n() :
    f_judge(z)
    butN.pack(pady= 30)


#１～９問目までの選択ボタン（正誤判定を行わない場合）
def btn_a_5() :
    global h
    if w == l :
        h += 1
    frame_1.pack_forget()
    frame_2.pack_forget()
    f_stop()
    lab_j["fg"] = "#f02247"
    quest()

def btn_b_5() :
    global h
    if x == l :
        h += 1
    frame_1.pack_forget()
    frame_2.pack_forget()
    f_stop()
    lab_j["fg"] = "#f02247"
    quest()

def btn_c_5() :
    global h
    if y == l :
        h += 1
    frame_1.pack_forget()
    frame_2.pack_forget()
    f_stop()
    lab_j["fg"] = "#f02247"
    quest()

def btn_d_5() :
    global h
    if z == l :
        h += 1
    frame_1.pack_forget()
    frame_2.pack_forget()
    f_stop()
    lab_j["fg"] = "#f02247"
    quest()


#10問目の選択ボタン
def btn_5() :
    lab_up.place_forget()
    root.bind("<Return>", key_result)
    if d == 5 :
        lab_r["font"] = f_24
        frame_q.pack_forget()
        lab_r.pack(pady = 100)
        lab_s.pack(pady = 20)
        butR.pack()
    elif d == 1 :
        canvas_img_middle.place(relx = 0.6, rely = 0.05)
        butR.pack(pady = 20)
    elif d == 2 :
        canvas_img_middle.place(x = 800, y = 350)
        butR.pack(pady = 20)
    else :
        canvas_img.place(relx = 0.6, rely = 0.2)
        lab_r.pack(pady = 10)
        butR.pack(pady = 5)

def btn_a_r() :
    f_judge(w)
    btn_5()

def btn_b_r() :
    f_judge(x)
    btn_5()

def btn_c_r() :
    f_judge(y)
    btn_5()

def btn_d_r() :
    f_judge(z)
    btn_5()

def key_result(event) :
    butR["state"] = "active"
    root.after(200, lambda:f_effect(butR, f_result()))


#「ホームに戻る」ボタン
def f_home() :
    f_set()
    f_start()


#「もう一度クイズする」ボタン
def f_return() :
    f_set()
    f_choice()


#「終了」ボタン
def f_bye() :
    root.destroy()

def f_end() :
    f_set()
    lab_b.pack(expand = True)
    root.after(500, lambda:f_bye())


#結果表示画面
def f_result() :
    global k, comment, com, com_list, id_ex, id_re, id_home
    lab_num.pack_forget()
    lab_j.pack_forget()
    lab_s.pack_forget()
    canvas_img.place_forget()
    canvas_img_middle.place_forget()
    canvas.pack_forget()
    canvas.delete("all")
    frame_q.pack_forget()
    frame_5.pack_forget()
    butR.pack_forget()
    if h < 4 :
        k = 4
        canvas_img_middle.itemconfig("middle", image = img_phone_middle)
    elif h < 6 :
        k = 3
        canvas_img_middle.itemconfig("middle", image = img_pc_middle)
    elif h < 8 :
        k = 2
        canvas_img_middle.itemconfig("middle", image = img_book_middle)
    elif h < 10 :
        k = 1
        canvas_img_middle.itemconfig("middle", image = img_yell_middle)
    else :
        k = 0
        canvas_img_middle.itemconfig("middle", image = img_happy_middle)
    lab_r["text"] = f"\n\n{you}さんの結果は\n\n10問中{h}問正解"
    butE["command"] = lambda:f_explain()
    butReset["command"] = lambda:f_return()
    butHome["command"] = lambda:f_home()
    lab_r.pack(pady = 10)
    lab_c.pack(padx = 200, pady = 20, anchor = tk.W)
    lab_c.lower()
    if d == 3 :
        butE.pack(pady = 20)
        id_ex = root.bind("<Key-e>", key_ex)
        id_re = root.bind("<Key-r>", f_none)
    else :
        butReset.pack(pady = 20)
        id_ex = root.bind("<Key-e>", f_none)
        id_re = root.bind("<Key-r>", key_re)
    frame_r.pack(pady = 20)
    butHome.pack(side = tk.LEFT, padx = 80)
    id_home = root.bind("<Key-h>", key_home)
    butFin.pack(side = tk.LEFT, padx = 100)
    canvas_img_middle.place(x = 880, y = 150)
    comment = list(result[k])
    com, com_list = 0, comment[0]
    f_comment()
    root.bind("<Return>", key_end)

def key_end(event) :
    butFin["state"] = "active"
    root.after(200, lambda:f_effect(butFin, f_end()))

def f_comment() :
    global com, comment, com_id, com_list
    lab_c["text"] = com_list + "　" * (len(comment) - 1 - com)
    if com < len(comment) - 1 :
        com_id = root.after(50, lambda:f_comment())
        com += 1
        com_list += comment[com]
    else :
        lab_c["text"] = com_list


#正答・解説表示画面
def f_explain() :
    global id_re, id_ex
    id_ex = root.bind("<Key-e>", f_none)
    id_re = root.bind("<Key-r>", key_re)
    root.after_cancel(com_id)
    lab_r.pack_forget()
    lab_c.pack_forget()
    butE.pack_forget()
    frame_r.pack_forget()
    canvas_img_middle.place_forget()
    canvas_img_small.place(x = 800, y = 0)
    lab_e.pack(expand = True)
    canvas_2.pack()
    bar_y_2.pack(side = tk.RIGHT, fill = tk.Y)
    bar_y_2.config(command = canvas_2.yview)
    canvas_2.config(yscrollcommand = bar_y_2.set)
    canvas_2.config(scrollregion = (0, 0, 0, 3280))
    canvas_img_small.itemconfig("small", image = img_idea_small)
    for s in range(10) :
        canvas_2.create_text(70, 34 + 330 * s, text = f"【第{s + 1}問】", font = f_20)
        canvas_2.create_text(140, 19 + 330 * s, text = qu[s + 1], font = f_20, width = 780, anchor = tk.NW)
        canvas_2.create_text(70, 94 + 330 * s, text = "【正答】", font = f_20)
        canvas_2.create_text(140, 94 + 330 * s, text = an[s + 1], font = f_20, anchor = tk.W)
        canvas_2.create_text(70, 154 + 330 * s, text = "【解説】", font = f_20)
        canvas_2.create_text(140, 139 + 330 * s, text = ex[s + 1], font = f_20, width = 780, anchor = tk.NW)
        canvas_2.create_line(20, 329 + 330 * s, 910, 329 + 330 * s)
    frame_r.pack(side = tk.RIGHT)
    butHome.pack(side = tk.LEFT)
    butFin.pack(side = tk.LEFT, padx = 70)
    butReset.pack(side = tk.RIGHT, padx = 50, pady = 59, expand = 1)
        

f_set()
f_start()
root.mainloop()
