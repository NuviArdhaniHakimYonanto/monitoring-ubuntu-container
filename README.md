# Lab Monitoring Server dan Container

## Tujuan
Memantau resource Ubuntu dan status container, dengan alert ke Telegram.

## Teknologi
Ubuntu (VMware), Docker Compose, Prometheus, Grafana, cAdvisor, node_exporter

## Alur
cAdvisor + node_exporter → Prometheus → Grafana → Telegram

## Cara menjalankan
sudo docker compose up -d
Grafana: http://IP-VM:3001

## Hasil
![Dashboard container](screenshots/04-dashboard-container.png)

## Troubleshooting
| Masalah | Penyebab | Solusi |
|---|---|---|
| Data source gagal | URL memakai localhost | pakai http://prometheus:9090 |
| Compose error | indentasi YAML salah | node-exporter di bawah services |
| Telegram 404 | token tidak lengkap | salin token penuh |
| chat not found | Chat ID berisi teks JSON | isi angkanya saja |
