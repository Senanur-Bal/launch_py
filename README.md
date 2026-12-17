# İki Kaplumbağa Launch Dosyası (`launch_py`)

Bu proje, **Ubuntu 22.04** ve **ROS 2 Humble** üzerinde geliştirilen `launch_py` paketi kapsamında hazırlanmış **İki Kaplumbağa Launch Dosyası** ödevini içerir. Amaç, tek bir launch dosyası (`iki_kaplumbaga.launch.py`) aracılığıyla iki ayrı `turtlesim_node` simülatörünü ve her biri için `daire_param` hareket düğümünü `kt1` ve `kt2` isim alanları (`namespace`) altında birbirine karışmadan başlatmak, hız parametrelerini komut satırı argümanlarıyla (`hiz1`, `hiz2`) veya bonus olarak YAML dosyasından (`use_yaml:=true`) yönetmektir.

---

## Ödevin Kapsamı ve Mimari Yaklaşım

- **İki Ayrı Simülatör (`kt1` ve `kt2`):** `turtlesim` paketindeki `turtlesim_node` düğümü `/kt1` ve `/kt2` isim alanları altında ayrı pencereler ve ayrı topic ağaçlarıyla başlatılır.
- **Bağıl Topic ve İzolasyon:** `daire_param` düğümü, kendi isim alanının altındaki bağıl `turtle1/cmd_vel` topic'ine `geometry_msgs/msg/Twist` mesajları yayınlar. Böylece `/kt1` düğümleri yalnızca `/kt1/turtle1/cmd_vel` üzerinden `/kt1/sim` düğümüne, `/kt2` düğümleri de yalnızca `/kt2/turtle1/cmd_vel` üzerinden `/kt2/sim` düğümüne bağlanır; isim alanları arasında çapraz bağlantı oluşmaz.
- **Komut Satırı Argümanları (`hiz1`, `hiz2`):** Launch dosyasında tanımlanan `hiz1` ve `hiz2` argümanları sayesinde iki kaplumbağanın doğrusal hızları (`linear_x`) terminalden bağımsız olarak verilebilir.
- **Bonus — YAML Parametre Okuma (`use_yaml:=true`):** `config/iki_kaplumbaga.yaml` dosyasında tanımlanan parametreler `use_yaml:=true` argümanı verildiğinde düğümlere aktarılır.

---

## Düğüm ve Topic Grafiği ve Simülasyon Görüntüleri

Komut satırı argümanları (`hiz1`, `hiz2`) ile çalıştırma:
![iki_kaplumbaga](iki_kaplumbaga.jpeg)

Bu görüntüde `ros2 launch launch_py iki_kaplumbaga.launch.py hiz1:=1.2 hiz2:=2.2` komutuyla başlatılan iki `turtlesim_node` penceresi ve iki `daire_param` hareket düğümü görülüyor; `/kt1` ve `/kt2` isim alanlarındaki kaplumbağalar kendi pencerelerinde dairesel yörünge çiziyor.

Bonus — YAML dosyası (`use_yaml:=true`) ile çalıştırma:
![yaml](yaml.jpeg)

Bu görüntüde `ros2 launch launch_py iki_kaplumbaga.launch.py use_yaml:=true` komutuyla çalıştırılan bonus YAML modu görülüyor; düğümler parametrelerini `config/iki_kaplumbaga.yaml` dosyasından okuyarak iki kaplumbağayı ayrı pencerelerde hareket ettiriyor.

`rqt_graph` düğüm ve topic bağlantı grafiği:
![rqt_graph](rqt_graph.jpeg)

Bu `rqt_graph` diyagramında `/kt1` ve `/kt2` isim alanlarının birbirinden izole olduğu açıkça görülüyor; `/kt1/daire_param_1` yalnızca `/kt1/turtle1/cmd_vel` üzerinden `/kt1/sim` düğümüne, `/kt2/daire_param_2` ise yalnızca `/kt2/turtle1/cmd_vel` üzerinden `/kt2/sim` düğümüne bağlanıyor ve isim alanları arasında çapraz bağlantı bulunmuyor.

---

## Kurulum, Derleme ve Kaynaklama

ROS 2 Humble ortamını ve çalışma alanını (`~/ros2_ws`) hazırladıktan sonra paketi derleyip `install/setup.bash` dosyasını kaynaklamak gerekir:

```
source /opt/ros/humble/setup.bash
cd ~/ros2_ws
colcon build --packages-select launch_py
source install/setup.bash

```
---

## Çalıştırma Komutları

1. Komut Satırı Argümanlarıyla (hiz1 ve hiz2) Çalıştırma

İki kaplumbağayı komut satırından verilen hiz1 ve hiz2 hız argümanlarıyla başlatmak için:

```
source ~/ros2_ws/install/setup.bash
ros2 launch launch_py iki_kaplumbaga.launch.py hiz1:=1.2 hiz2:=2.2

```

2. Bonus — Parametreleri YAML Dosyasından Okuyarak Çalıştırma

config/iki_kaplumbaga.yaml dosyasında tanımlanan hız ve açısal hız parametrelerini kullanarak başlatmak için:

```
source ~/ros2_ws/install/setup.bash
ros2 launch launch_py iki_kaplumbaga.launch.py use_yaml:=true

```

3. rqt_graph ile Düğüm ve Topic Bağlantılarını İnceleme

Launch dosyası çalışırken yeni bir terminal açıp düğümler ve topic'ler arasındaki bağlantıyı görselleştirmek için:

```
source ~/ros2_ws/install/setup.bash
rqt_graph

```
---

## Dosya Yapısı

`~/ros2_ws/src/launch_py` paket dizini şu şekilde yapılandırılmıştır:

```text
launch_py/
├── config/
│   └── iki_kaplumbaga.yaml        # Bonus: kt1 ve kt2 düğümleri için YAML parametreleri
├── launch/
│   ├── daire_param.launch.py      # Önceki tek kaplumbağa/parametre launch çalışması
│   └── iki_kaplumbaga.launch.py   # İki kaplumbağa, argümanlar (hiz1, hiz2) ve YAML desteği
├── launch_py/
│   ├── __init__.py
│   └── daire_param.py             # linear_x ve angular_z parametreleriyle Twist yayınlayan düğüm
├── resource/
│   └── launch_py
├── iki_kaplumbaga.jpeg            # Komut satırı argümanlarıyla çalışan iki kaplumbağa görüntüsü
├── rqt_graph.jpeg                  # Düğüm ve topic bağlantı grafiği
├── yaml.jpeg                      # Bonus YAML modu çalıştırma ekran görüntüsü
├── package.xml                    # Paket bağımlılıkları (rclpy, turtlesim, launch, launch_ros)
├── setup.cfg                      # Kurulum yapılandırması
├── setup.py                       # Console script ve launch/config data_files tanımları
└── README.md                      # Proje dokümantasyonu ve komutlar
```
