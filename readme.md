PertekAI - Local Privacy-First AI Assistant

🛡️ Privacy by Design

PertekAI is a locally-executing AI assistant built with privacy as its core principle. It operates entirely on your device with zero data collection, zero network transmission, and zero external dependencies after initial setup.

🔧 Technical Implementation

Core Architecture

· 100% Offline Operation: No internet connection required post-installation
· Ephemeral Processing: All computations occur in memory without persistent storage
· Model Flexibility: Supports various transformer models based on user preference
· Cross-Platform Compatibility: Works on Windows, macOS, and Linux systems

⚙️ Installation & Setup

Prerequisites

```bash
# Verify Python installation (3.8 or higher required)
python --version

# Install core dependencies
pip install transformers torch tkinter

# Optional: Install additional dependencies for extended functionality
# pip install numpy pandas scikit-learn
```

Model Configuration

PertekAI supports multiple transformer models. The current default configuration utilizes a lightweight model optimized for local execution. For more powerful models, check the appropriate configuration file. Users can modify the model selection in the configuration file based on their hardware capabilities and performance requirements.

🚀 Execution

Starting the Application

```bash
# Navigate to the application directory
cd /path/to/pertekai

# Launch the application
python pertekai.py
```

Operational Characteristics

· Terminal-Based Launch: Utilizes the system terminal for initialization
· Immediate Availability: Starts processing within seconds of launch
· Resource Efficient: Optimized for consumer-grade hardware
· Graceful Termination: Clean exit without residual processes

📋 System Requirements

Minimum Specifications

· Processor: x86-64 compatible CPU
· Memory: 8 GB RAM (16 GB recommended for larger models)
· Storage: 5 GB available space for models and dependencies
· Python: Version 3.8 or newer

Recommended Specifications

· Processor: Modern multi-core CPU
· Memory: 16 GB RAM or higher
· Storage: SSD with 10 GB available space
· GPU: Optional but recommended for enhanced performance

🔄 Usage Workflow

1. Initialization: Launch application via terminal command
2. Model Loading: Local model loads into memory (initial load may take 30-60 seconds)
3. Interactive Session: Process queries and tasks locally
4. Session Termination: Close application - all session data is purged

⚠️ Important Considerations

Privacy Guarantees

· No Data Persistence: All session data is volatile and cleared upon exit
· No Telemetry: Absolutely no usage tracking or analytics
· No Cloud Integration: Complete isolation from external services
· No User Identification: Anonymous operation without accounts or profiles

Limitations (Beta Phase)

· Manual dependency management required
· Terminal-based initialization only
· Model updates require manual intervention
· Advanced features under active development

🛠️ Troubleshooting

Common Issues

· Import Errors: Verify all dependencies are installed correctly
· Memory Issues: Consider using a smaller model or increasing system RAM
· Performance Lag: Ensure adequate system resources and close unnecessary applications

Support

For technical issues, consult the source code documentation or create an issue in the repository with detailed system specifications and error logs.

📄 License

This project is licensed under the GNU General Public License v3.0. See the LICENSE file for complete terms.

---

Version: Beta 1.0 | Last Updated: 2024

---

PertekAI - Yerel Gizlilik Odaklı AI Asistanı

🛡️ Gizlilik Öncelikli Tasarım

PertekAI, gizliliği temel prensip olarak benimseyen, yerel olarak çalışan bir AI asistanıdır. Sıfır veri toplama, sıfır ağ iletimi ve sıfır harici bağımlılık ile tamamen cihazınızda çalışır.

🔧 Teknik Uygulama

Çekirdek Mimari

· %100 Çevrimdışı Çalışma: Kurulum sonrası internet bağlantısı gerekmez
· Geçici İşleme: Tüm hesaplamalar kalıcı depolama olmadan bellek üzerinde gerçekleşir
· Model Esnekliği: Kullanıcı tercihine göre çeşitli transformer modellerini destekler
· Çapraz Platform Uyumluluğu: Windows, macOS ve Linux sistemlerinde çalışır

⚙️ Kurulum ve Yapılandırma

Ön Gereksinimler

```bash
# Python kurulumunu doğrulayın (3.8 veya üstü gerekli)
python --version

# Temel bağımlılıkları yükleyin
pip install transformers torch tkinter

# İsteğe bağlı: Genişletilmiş işlevsellik için ek bağımlılıklar
# pip install numpy pandas scikit-learn
```

Model Yapılandırması

PertekAI birden fazla transformer modelini destekler. Mevcut varsayılan yapılandırma, yerel çalıştırma için optimize edilmiş hafif bir model kullanır. Daha güçlü modeller için uygun dosyaya bakınız. Kullanıcılar donanım yeteneklerine ve performans gereksinimlerine göre model seçimini yapılandırma dosyasında değiştirebilir.

🚀 Çalıştırma

Uygulamayı Başlatma

```bash
# Uygulama dizinine gidin
cd /pertekai/yolu

# Uygulamayı başlatın
python pertekai.py
```

Çalışma Özellikleri

· Terminal Tabanlı Başlatma: Başlatma için sistem terminalini kullanır
· Anında Kullanılabilirlik: Başlatmadan saniyeler sonra işleme başlar
· Kaynak Verimliliği: Tüketici seviyesi donanım için optimize edilmiştir
· Düzgün Sonlandırma: Artık işlem bırakmadan temiz çıkış

📋 Sistem Gereksinimleri

Minimum Özellikler

· İşlemci: x86-64 uyumlu CPU
· Bellek: 8 GB RAM (daha büyük modeller için 16 GB önerilir)
· Depolama: Modeller ve bağımlılıklar için 5 GB boş alan
· Python: 3.8 veya daha yeni sürüm

Önerilen Özellikler

· İşlemci: Modern çok çekirdekli CPU
· Bellek: 16 GB RAM veya üzeri
· Depolama: 10 GB boş alanlı SSD
· GPU: İsteğe bağlı ancak gelişmiş performans için önerilir

🔄 Kullanım İş Akışı

1. Başlatma: Terminal komutu ile uygulamayı çalıştırın
2. Model Yükleme: Yerel model belleğe yüklenir (ilk yükleme 30-60 saniye sürebilir)
3. Etkileşimli Oturum: Sorguları ve görevleri yerel olarak işleyin
4. Oturum Sonlandırma: Uygulamayı kapatın - tüm oturum verileri temizlenir

⚠️ Önemli Hususlar

Gizlilik Garantileri

· Veri Kalıcılığı Yok: Tüm oturum verileri geçicidir ve çıkışta temizlenir
· Telemetri Yok: Kesinlikle kullanım takibi veya analiz yok
· Bulut Entegrasyonu Yok: Harici servislerden tam izolasyon
· Kullanıcı Tanımlama Yok: Hesap veya profil olmadan anonim çalışma

Kısıtlamalar (Beta Aşaması)

· Manuel bağımlılık yönetimi gerektirir
· Sadece terminal tabanlı başlatma
· Model güncellemeleri manuel müdahale gerektirir
· Gelişmiş özellikler aktif geliştirme aşamasında

🛠️ Sorun Giderme

Yaygın Sorunlar

· İçe Aktarma Hataları: Tüm bağımlılıkların doğru kurulduğunu doğrulayın
· Bellek Sorunları: Daha küçük bir model kullanmayı düşünün veya sistem RAM'ini artırın
· Performans Gecikmesi: Yeterli sistem kaynakları olduğundan ve gereksiz uygulamaları kapattığınızdan emin olun

Destek

Teknik sorunlar için kaynak kod dokümantasyonuna başvurun veya detaylı sistem özellikleri ve hata kayıtları ile repository'de bir issue oluşturun.

📄 Lisans

Bu proje GNU General Public License v3.0 altında lisanslanmıştır. Tam şartlar için LICENSE dosyasına bakın.

---

Sürüm: Beta 1.0 | Son Güncelleme: 2024