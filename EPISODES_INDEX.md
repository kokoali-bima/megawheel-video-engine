# EPISODES_INDEX — identitas pasti setiap episode MegaWheel Arena

> Dibuat otomatis oleh `generators/publishing/episodes.py` (2027-01-02 05:02) setiap approve/reject/upload. **Jangan diedit manual.** Sumber data: `PRODUCTION_REGISTRY.json`.

## Cara mengenali episode (wajib untuk semua agent)

1. **Nomor episode = kunci utama.** "Ep. 1" selalu berarti VIDEO_ID di kartu Ep. 1 di bawah, bukan urutan render, tanggal di nama folder, atau nomor seed.
2. Nomor seed ≠ nomor episode. Contoh: `SIM_LAVA_V2_S003` adalah **Ep. 8**, bukan Ep. 3.
3. Hanya folder `renders/megawheel_arena/S01/E0NN_*` yang berisi episode. Folder `pending/` = belum di-approve, `rejected/` = ditolak. Keduanya **bukan** episode dan tidak boleh diupload.
4. Sebelum upload atau menjawab pertanyaan tentang "Ep. N", cocokkan tiga hal: VIDEO_ID, path MP4, judul.
5. Ragu? Jalankan `./venv/bin/python generators/publishing/episodes.py list` di `/root/video-engine`.

## Ringkasan

| Ep | VIDEO_ID | Seri | Status | Jadwal tayang (ET) | URL |
|---|---|---|---|---|---|
| 1 | `SIM_POTHOLES_V2_S001` | potholes | UPLOADED_SCHEDULED 2026-10-02T15:00:00Z | Fri 2026-10-02 11:00 | https://www.youtube.com/shorts/PwlO0ptmi-c |
| 2 | `SIM_BUMPS_V2_S002` | bumps | UPLOADED_SCHEDULED 2026-09-30T19:00:00Z | Wed 2026-09-30 15:00 | https://www.youtube.com/shorts/dVBtbf8Bi_Q |
| 3 | `SIM_POTHOLES_V2_S003` | potholes | UPLOADED_SCHEDULED 2026-09-30T23:00:00Z | Wed 2026-09-30 19:00 | https://www.youtube.com/shorts/yf0y4R83hto |
| 4 | `SIM_BUMPS_V2_S004` | bumps | UPLOADED_SCHEDULED 2026-10-01T15:00:00Z | Thu 2026-10-01 11:00 | https://www.youtube.com/shorts/3CfgGpkOx3Q |
| 5 | `SIM_POTHOLES_V2_S005` | potholes | UPLOADED_SCHEDULED 2026-10-01T19:00:00Z | Thu 2026-10-01 15:00 | https://www.youtube.com/shorts/xEWas3W61QU |
| 6 | `SIM_BUMPS_V2_S006` | bumps | UPLOADED_SCHEDULED 2026-10-01T23:00:00Z | Thu 2026-10-01 19:00 | https://www.youtube.com/shorts/nXlV3f6Wux8 |
| 7 | `SIM_SPLASH_V2_S007` | splash | UPLOADED_SCHEDULED 2026-10-03T15:00:00Z | Sat 2026-10-03 11:00 | https://www.youtube.com/shorts/0FEC9QmNYw0 |
| 8 | `SIM_LAVA_V2_S003` | lava | UPLOADED_SCHEDULED 2026-10-04T15:00:00Z | Sun 2026-10-04 11:00 | https://www.youtube.com/shorts/LIP2P98Be6M |
| 9 | `SIM_RACE25D_V1_S001` | race25d | UPLOADED_SCHEDULED 2026-10-02T19:00:00Z | Fri 2026-10-02 15:00 | https://www.youtube.com/shorts/lA92He_9FeQ |
| 10 | `SIM_RACE25D_V2_S002` | race25d | UPLOADED_SCHEDULED 2026-10-03T19:00:00Z | Sat 2026-10-03 15:00 | https://www.youtube.com/shorts/0o6TY6tXF_c |
| 11 | `SIM_RACE25D_V2_S003` | race25d | UPLOADED_SCHEDULED 2026-10-04T19:00:00Z | Sun 2026-10-04 15:00 | https://www.youtube.com/shorts/WinoMp1Dmzw |
| 12 | `SIM_RACE25D_V2_S004` | race25d | UPLOADED_SCHEDULED 2026-10-05T19:00:00Z | Mon 2026-10-05 15:00 | https://www.youtube.com/shorts/ABojeEOuK4M |
| 13 | `SIM_RACE25D_V2_S005` | race25d | UPLOADED_SCHEDULED 2026-10-06T19:00:00Z | Tue 2026-10-06 15:00 | https://www.youtube.com/shorts/qePl8AzQ9Rw |
| 14 | `SIM_RACE25D_V2_S006` | race25d | UPLOADED_SCHEDULED 2026-10-07T19:00:00Z | Wed 2026-10-07 15:00 | https://www.youtube.com/shorts/_CL0pzpWPTg |
| 15 | `SIM_RACE25D_V2_S007` | race25d | UPLOADED_SCHEDULED 2026-10-08T19:00:00Z | Thu 2026-10-08 15:00 | https://www.youtube.com/shorts/grvQnQ1E94k |
| 16 | `SIM_SPLASH_V2_S011` | splash | UPLOADED_SCHEDULED 2026-10-05T15:00:00Z | Mon 2026-10-05 11:00 | https://www.youtube.com/shorts/_lZj6d402lU |
| 17 | `SIM_POTHOLES_V2_S007` | potholes | UPLOADED_SCHEDULED 2026-10-06T15:00:00Z | Tue 2026-10-06 11:00 | https://www.youtube.com/shorts/15-W4OJNtt4 |
| 18 | `SIM_BUMPS_V2_S010` | bumps | UPLOADED_SCHEDULED 2026-10-07T15:00:00Z | Wed 2026-10-07 11:00 | https://www.youtube.com/shorts/dO6mPkPhO70 |
| 19 | `SIM_LAVA_V2_S021` | lava | UPLOADED_SCHEDULED 2026-10-08T15:00:00Z | Thu 2026-10-08 11:00 | https://www.youtube.com/shorts/6YB8aBiEn_o |
| 20 | `SIM_SPLASH_V2_S012` | splash | UPLOADED_SCHEDULED 2026-10-09T15:00:00Z | Fri 2026-10-09 11:00 | https://www.youtube.com/shorts/16KM8XY8BCA |
| 21 | `SIM_POTHOLES_V2_S008` | potholes | UPLOADED_SCHEDULED 2026-10-10T15:00:00Z | Sat 2026-10-10 11:00 | https://www.youtube.com/shorts/ggvN5p10cfQ |
| 22 | `SIM_SMASH25D_V4_S001` | smash25d | UPLOADED_SCHEDULED 2026-10-02T23:00:00Z | Fri 2026-10-02 19:00 | https://www.youtube.com/shorts/Q-7067tL0A8 |
| 23 | `SIM_SMASH25D_V4_S003` | smash25d | UPLOADED_SCHEDULED 2026-10-03T23:00:00Z | Sat 2026-10-03 19:00 | https://www.youtube.com/shorts/ZjUnuZvelKY |
| 24 | `SIM_SMASH25D_V4_S007` | smash25d | UPLOADED_SCHEDULED 2026-10-04T23:00:00Z | Sun 2026-10-04 19:00 | https://www.youtube.com/shorts/RCBE3lgA2uo |
| 25 | `SIM_SMASH25D_V4_S008` | smash25d | UPLOADED_SCHEDULED 2026-10-05T23:00:00Z | Mon 2026-10-05 19:00 | https://www.youtube.com/shorts/5ljCNw1Hnlg |
| 26 | `SIM_SMASH25D_V4_S011` | smash25d | UPLOADED_SCHEDULED 2026-10-06T23:00:00Z | Tue 2026-10-06 19:00 | https://www.youtube.com/shorts/eQQzWYXAda8 |
| 27 | `SIM_SMASH25D_V4_S012` | smash25d | UPLOADED_SCHEDULED 2026-10-07T23:00:00Z | Wed 2026-10-07 19:00 | https://www.youtube.com/shorts/pjx_weAS40w |
| 28 | `SIM_SMASH25D_V4_S014` | smash25d | UPLOADED_SCHEDULED 2026-10-08T23:00:00Z | Thu 2026-10-08 19:00 | https://www.youtube.com/shorts/ZXEi9fG7RZA |
| 29 | `SIM_SMASH25D_V4_S015` | smash25d | UPLOADED_SCHEDULED 2026-10-09T23:00:00Z | Fri 2026-10-09 19:00 | https://www.youtube.com/shorts/AbvICeQ1lPE |
| 30 | `SIM_POTHOLES_V2_S021` | potholes | UPLOADED_SCHEDULED 2026-10-11T15:00:00Z | Sun 2026-10-11 11:00 | https://www.youtube.com/shorts/S1t8T9lwAMs |
| 31 | `SIM_RACE25D_V4_S036` | race25d | UPLOADED_SCHEDULED 2026-10-09T19:00:00Z | Fri 2026-10-09 15:00 | https://www.youtube.com/shorts/vZFKVw21xA8 |
| 32 | `SIM_SMASH25D_V5_S002` | smash25d | UPLOADED_SCHEDULED 2026-10-10T23:00:00Z | Sat 2026-10-10 19:00 | https://www.youtube.com/shorts/k9fMTUKrdeA |
| 33 | `SIM_POTHOLES_V2_S022` | potholes | UPLOADED_SCHEDULED 2026-10-12T15:00:00Z | Mon 2026-10-12 11:00 | https://www.youtube.com/shorts/hBNWKl7lX6I |
| 34 | `SIM_RACE25D_V4_S045` | race25d | UPLOADED_SCHEDULED 2026-10-10T19:00:00Z | Sat 2026-10-10 15:00 | https://www.youtube.com/shorts/nYMwvHZvwmY |
| 35 | `SIM_SMASH25D_V5_S003` | smash25d | UPLOADED_SCHEDULED 2026-10-11T23:00:00Z | Sun 2026-10-11 19:00 | https://www.youtube.com/shorts/etUL6wxoccA |
| 36 | `SIM_LAVA_POTHOLES_V2_S025` | lava_potholes | UPLOADED_SCHEDULED 2026-10-13T15:00:00Z | Tue 2026-10-13 11:00 | https://www.youtube.com/shorts/8XC7Jkb0aZA |
| 37 | `SIM_RACE25D_V4_S040` | race25d | UPLOADED_SCHEDULED 2026-10-11T19:00:00Z | Sun 2026-10-11 15:00 | https://www.youtube.com/shorts/1aa8NVWoMhQ |
| 38 | `SIM_SMASH25D_V5_S004` | smash25d | UPLOADED_SCHEDULED 2026-10-12T23:00:00Z | Mon 2026-10-12 19:00 | https://www.youtube.com/shorts/1g38LQv-7k8 |
| 39 | `SIM_POTHOLES_V2_S027` | potholes | UPLOADED_SCHEDULED 2026-10-14T15:00:00Z | Wed 2026-10-14 11:00 | https://www.youtube.com/shorts/_ep2xhmCcMg |
| 40 | `SIM_RACE25D_V4_S037` | race25d | UPLOADED_SCHEDULED 2026-10-12T19:00:00Z | Mon 2026-10-12 15:00 | https://www.youtube.com/shorts/Gp7yvNydnKs |
| 41 | `SIM_SMASH25D_V5_S005` | smash25d | UPLOADED_SCHEDULED 2026-10-13T23:00:00Z | Tue 2026-10-13 19:00 | https://www.youtube.com/shorts/2ekvyKZl7v8 |
| 42 | `SIM_LAVA_POTHOLES_V2_S026` | lava_potholes | UPLOADED_SCHEDULED 2026-10-15T15:00:00Z | Thu 2026-10-15 11:00 | https://www.youtube.com/shorts/ivasm__dTxM |
| 43 | `SIM_RACE25D_V4_S044` | race25d | UPLOADED_SCHEDULED 2026-10-13T19:00:00Z | Tue 2026-10-13 15:00 | https://www.youtube.com/shorts/MsJCeAgnOrY |
| 44 | `SIM_SMASH25D_V5_S008` | smash25d | UPLOADED_SCHEDULED 2026-10-14T23:00:00Z | Wed 2026-10-14 19:00 | https://www.youtube.com/shorts/qNLPmagWH3M |
| 45 | `SIM_BUMPS_V2_S021` | bumps | UPLOADED_SCHEDULED 2026-10-16T15:00:00Z | Fri 2026-10-16 11:00 | https://www.youtube.com/shorts/Sh2WfMcLj-M |
| 46 | `SIM_RACE25D_V4_S046` | race25d | UPLOADED_SCHEDULED 2026-10-14T19:00:00Z | Wed 2026-10-14 15:00 | https://www.youtube.com/shorts/BJhlWYkiHF8 |
| 47 | `SIM_SMASH25D_V5_S009` | smash25d | UPLOADED_SCHEDULED 2026-10-15T23:00:00Z | Thu 2026-10-15 19:00 | https://www.youtube.com/shorts/eWqvYeCTWqk |
| 48 | `SIM_POTHOLES_V2_S031` | potholes | UPLOADED_SCHEDULED 2026-10-17T15:00:00Z | Sat 2026-10-17 11:00 | https://www.youtube.com/shorts/c8Y6AecAUCI |
| 49 | `SIM_RACE25D_V4_S043` | race25d | UPLOADED_SCHEDULED 2026-10-15T19:00:00Z | Thu 2026-10-15 15:00 | https://www.youtube.com/shorts/6HkCyVZqXrc |
| 50 | `SIM_POTHOLES_V2_S028` | potholes | UPLOADED_SCHEDULED 2026-10-18T15:00:00Z | Sun 2026-10-18 11:00 | https://www.youtube.com/shorts/8_uVESE2cr4 |
| 51 | `SIM_POTHOLES_V2_S029` | potholes | UPLOADED_SCHEDULED 2026-10-19T15:00:00Z | Mon 2026-10-19 11:00 | https://www.youtube.com/shorts/JYouVAHqUeA |
| 52 | `SIM_DUNGEON_V2_S015` | dungeon | UPLOADED_SCHEDULED 2026-10-20T15:00:00Z | Tue 2026-10-20 11:00 | https://www.youtube.com/shorts/DERf3rVbKd0 |
| 53 | `SIM_RACE25D_V4_S048` | race25d | UPLOADED_SCHEDULED 2026-10-16T19:00:00Z | Fri 2026-10-16 15:00 | https://www.youtube.com/shorts/jbr_oreCvfY |
| 54 | `SIM_RACE25D_V4_S051` | race25d | UPLOADED_SCHEDULED 2026-10-17T19:00:00Z | Sat 2026-10-17 15:00 | https://www.youtube.com/shorts/puxQcUZoOdc |
| 55 | `SIM_RACE25D_V4_S055` | race25d | UPLOADED_SCHEDULED 2026-10-18T19:00:00Z | Sun 2026-10-18 15:00 | https://www.youtube.com/shorts/NaQ5MVI0etc |
| 56 | `SIM_RACE25D_V4_S056` | race25d | UPLOADED_SCHEDULED 2026-10-19T19:00:00Z | Mon 2026-10-19 15:00 | https://www.youtube.com/shorts/Wls3wOxIct0 |
| 57 | `SIM_SMASH25D_V5_S016` | smash25d | UPLOADED_SCHEDULED 2026-10-16T23:00:00Z | Fri 2026-10-16 19:00 | https://www.youtube.com/shorts/6eLjmpy02NM |
| 58 | `SIM_SMASH25D_V5_S017` | smash25d | UPLOADED_SCHEDULED 2026-10-17T23:00:00Z | Sat 2026-10-17 19:00 | https://www.youtube.com/shorts/0UhR4k8z9mk |
| 59 | `SIM_SMASH25D_V5_S018` | smash25d | UPLOADED_SCHEDULED 2026-10-18T23:00:00Z | Sun 2026-10-18 19:00 | https://www.youtube.com/shorts/2mJ7FCqvYTg |
| 60 | `SIM_RACE25D_V4_S047` | race25d | UPLOADED_SCHEDULED 2026-10-20T19:00:00Z | Tue 2026-10-20 15:00 | https://www.youtube.com/shorts/YsTdVDb4fWc |
| 61 | `SIM_RACE25D_V4_S057` | race25d | UPLOADED_SCHEDULED 2026-10-21T19:00:00Z | Wed 2026-10-21 15:00 | https://www.youtube.com/shorts/qs4m4wnQx2s |
| 62 | `SIM_SMASH25D_V5_S020` | smash25d | UPLOADED_SCHEDULED 2026-10-19T23:00:00Z | Mon 2026-10-19 19:00 | https://www.youtube.com/shorts/lym-XWogLPk |
| 63 | `SIM_SMASH25D_V5_S021` | smash25d | UPLOADED_SCHEDULED 2026-10-20T23:00:00Z | Tue 2026-10-20 19:00 | https://www.youtube.com/shorts/vZAkrIzQ7zQ |
| 64 | `SIM_PENDULUM_V2_S002` | pendulum | UPLOADED_SCHEDULED 2026-10-21T15:00:00Z | Wed 2026-10-21 11:00 | https://www.youtube.com/shorts/YTTl_1sokjE |
| 65 | `SIM_DOMINO_V2_S001` | domino | UPLOADED_SCHEDULED 2026-10-22T15:00:00Z | Thu 2026-10-22 11:00 | https://www.youtube.com/shorts/mVQhUTvk9ZI |
| 66 | `SIM_PINBALL_V2_S004` | pinball | UPLOADED_SCHEDULED 2026-10-23T15:00:00Z | Fri 2026-10-23 11:00 | https://www.youtube.com/shorts/qoeUhMg2-7Q |
| 67 | `SIM_RACE25D_V4_S058` | race25d | UPLOADED_SCHEDULED 2026-10-22T19:00:00Z | Thu 2026-10-22 15:00 | https://www.youtube.com/shorts/Guo_ikHKcMk |
| 68 | `SIM_RACE25D_V4_S059` | race25d | UPLOADED_SCHEDULED 2026-10-23T19:00:00Z | Fri 2026-10-23 15:00 | https://www.youtube.com/shorts/_BkZRCpEhPg |
| 69 | `SIM_RACE25D_V4_S060` | race25d | UPLOADED_SCHEDULED 2026-10-24T19:00:00Z | Sat 2026-10-24 15:00 | https://www.youtube.com/shorts/KIZF_hjOXJY |
| 70 | `SIM_SMASH25D_V5_S022` | smash25d | UPLOADED_SCHEDULED 2026-10-21T23:00:00Z | Wed 2026-10-21 19:00 | https://www.youtube.com/shorts/YOg4cwmPHdw |
| 71 | `SIM_SMASH25D_V5_S023` | smash25d | UPLOADED_SCHEDULED 2026-10-22T23:00:00Z | Thu 2026-10-22 19:00 | https://www.youtube.com/shorts/diUdJsm2_SM |
| 72 | `SIM_SMASH25D_V5_S024` | smash25d | UPLOADED_SCHEDULED 2026-10-23T23:00:00Z | Fri 2026-10-23 19:00 | https://www.youtube.com/shorts/ygW5VWZpx1c |
| 73 | `SIM_GAUNTLET_V2_S004` | gauntlet | UPLOADED_SCHEDULED 2026-10-24T15:00:00Z | Sat 2026-10-24 11:00 | https://www.youtube.com/shorts/VFZjvEaUpsc |
| 74 | `SIM_GAUNTLET_V2_S005` | gauntlet | UPLOADED_SCHEDULED 2026-10-25T15:00:00Z | Sun 2026-10-25 11:00 | https://www.youtube.com/shorts/xm-xShnbV_g |
| 75 | `SIM_LAVA_POTHOLES_V2_S028` | lava_potholes | UPLOADED_SCHEDULED 2026-10-26T15:00:00Z | Mon 2026-10-26 11:00 | https://www.youtube.com/shorts/lHByBBaLVXo |
| 76 | `SIM_RACE25D_V4_S061` | race25d | UPLOADED_SCHEDULED 2026-10-25T19:00:00Z | Sun 2026-10-25 15:00 | https://www.youtube.com/shorts/dpIG3zz0nQs |
| 77 | `SIM_RACE25D_V4_S063` | race25d | UPLOADED_SCHEDULED 2026-10-26T19:00:00Z | Mon 2026-10-26 15:00 | https://www.youtube.com/shorts/wJRlHjwcgWg |
| 78 | `SIM_SMASH25D_V5_S025` | smash25d | UPLOADED_SCHEDULED 2026-10-24T23:00:00Z | Sat 2026-10-24 19:00 | https://www.youtube.com/shorts/2FRVVI2q_vM |
| 79 | `SIM_SMASH25D_V5_S028` | smash25d | UPLOADED_SCHEDULED 2026-10-25T23:00:00Z | Sun 2026-10-25 19:00 | https://www.youtube.com/shorts/n7E87OZBYe8 |
| 80 | `SIM_SMASH25D_V5_S029` | smash25d | UPLOADED_SCHEDULED 2026-10-26T23:00:00Z | Mon 2026-10-26 19:00 | https://www.youtube.com/shorts/trI9Q77SAxU |
| 81 | `SIM_GAUNTLET_V2_S007` | gauntlet | UPLOADED_SCHEDULED 2026-10-27T15:00:00Z | Tue 2026-10-27 11:00 | https://www.youtube.com/shorts/Mb76nmh0YyM |
| 82 | `SIM_LAVA_POTHOLES_V2_S029` | lava_potholes | UPLOADED_SCHEDULED 2026-10-28T15:00:00Z | Wed 2026-10-28 11:00 | https://www.youtube.com/shorts/KZNCFqh33go |
| 83 | `SIM_PENDULUM_V2_S004` | pendulum | UPLOADED_SCHEDULED 2026-10-29T15:00:00Z | Thu 2026-10-29 11:00 | https://www.youtube.com/shorts/XTuIEMNarGE |
| 84 | `SIM_RACE25D_V4_S066` | race25d | UPLOADED_SCHEDULED 2026-10-27T19:00:00Z | Tue 2026-10-27 15:00 | https://www.youtube.com/shorts/4xdJO93mknM |
| 85 | `SIM_RACE25D_V4_S067` | race25d | UPLOADED_SCHEDULED 2026-10-28T19:00:00Z | Wed 2026-10-28 15:00 | https://www.youtube.com/shorts/cwG86oKxxwQ |
| 86 | `SIM_RACE25D_V4_S068` | race25d | UPLOADED_SCHEDULED 2026-10-29T19:00:00Z | Thu 2026-10-29 15:00 | https://www.youtube.com/shorts/PsnDA9kn7ig |
| 87 | `SIM_SMASH25D_V5_S030` | smash25d | UPLOADED_SCHEDULED 2026-10-27T23:00:00Z | Tue 2026-10-27 19:00 | https://www.youtube.com/shorts/i6zipDevoTA |
| 88 | `SIM_SMASH25D_V5_S032` | smash25d | UPLOADED_SCHEDULED 2026-10-28T23:00:00Z | Wed 2026-10-28 19:00 | https://www.youtube.com/shorts/8q9Bbk-An5U |
| 89 | `SIM_SMASH25D_V5_S034` | smash25d | UPLOADED_SCHEDULED 2026-10-29T23:00:00Z | Thu 2026-10-29 19:00 | https://www.youtube.com/shorts/jiixposH0eo |
| 90 | `SIM_POTHOLES_V2_S033` | potholes | UPLOADED_SCHEDULED 2026-10-30T15:00:00Z | Fri 2026-10-30 11:00 | https://www.youtube.com/shorts/LA5GZDAqS1U |
| 91 | `SIM_BUMPS_V2_S022` | bumps | UPLOADED_SCHEDULED 2026-10-31T15:00:00Z | Sat 2026-10-31 11:00 | https://www.youtube.com/shorts/yFWEjAOlIB4 |
| 92 | `SIM_RACE25D_V4_S069` | race25d | UPLOADED_SCHEDULED 2026-10-30T19:00:00Z | Fri 2026-10-30 15:00 | https://www.youtube.com/shorts/dfyq1sts3ZI |
| 93 | `SIM_RACE25D_V4_S070` | race25d | UPLOADED_SCHEDULED 2026-10-31T19:00:00Z | Sat 2026-10-31 15:00 | https://www.youtube.com/shorts/nuWeVdaiJe8 |
| 94 | `SIM_SMASH25D_V5_S036` | smash25d | UPLOADED_SCHEDULED 2026-10-30T23:00:00Z | Fri 2026-10-30 19:00 | https://www.youtube.com/shorts/ec1zc5iboQE |
| 95 | `SIM_SMASH25D_V5_S037` | smash25d | UPLOADED_SCHEDULED 2026-10-31T23:00:00Z | Sat 2026-10-31 19:00 | https://www.youtube.com/shorts/S6FoCd1kejM |
| 96 | `SIM_DOMINO_V2_S003` | domino | UPLOADED_SCHEDULED 2026-11-01T16:00:00Z | Sun 2026-11-01 11:00 | https://www.youtube.com/shorts/uHkmWJYEZvA |
| 97 | `SIM_PINBALL_V2_S006` | pinball | UPLOADED_SCHEDULED 2026-11-02T16:00:00Z | Mon 2026-11-02 11:00 | https://www.youtube.com/shorts/SaMAPLv7ErM |
| 98 | `SIM_DUNGEON_V2_S026` | dungeon | UPLOADED_SCHEDULED 2026-11-03T16:00:00Z | Tue 2026-11-03 11:00 | https://www.youtube.com/shorts/MsN81LV_nP4 |
| 99 | `SIM_DUNGEON_V2_S029` | dungeon | UPLOADED_SCHEDULED 2026-11-10T16:00:00Z | Mon 2026-11-09 18:23 | https://www.youtube.com/shorts/-AXUqUCBwBk |
| 100 | `SIM_DUNGEON_V2_S031` | dungeon | UPLOADED_SCHEDULED 2026-11-17T16:00:00Z | Mon 2026-11-16 11:00 | https://www.youtube.com/shorts/30CLnhlfxQI |
| 101 | `SIM_DUNGEON_V2_S032` | dungeon | UPLOADED_SCHEDULED 2026-11-24T16:00:00Z | Mon 2026-11-23 11:00 | https://www.youtube.com/shorts/zxPurjmlF6w |
| 102 | `SIM_DUNGEON_V2_S038` | dungeon | UPLOADED_SCHEDULED 2026-12-01T16:00:00Z | Mon 2026-11-30 11:00 | https://www.youtube.com/shorts/U3oGHMwFI0I |
| 103 | `SIM_SPLASH_V2_S013` | splash | UPLOADED_SCHEDULED 2026-11-04T16:00:00Z | Wed 2026-11-04 11:00 | https://www.youtube.com/shorts/qLmoNh8nyEU |
| 104 | `MW_SPLASH_3D_S021` | splash | UPLOADED_SCHEDULED 2026-11-05T16:00:00Z | Thu 2026-11-05 11:00 | https://www.youtube.com/shorts/0qVPxSCaBUI |
| 105 | `MW_RACE_3D_S071` | race25d | UPLOADED_SCHEDULED 2026-11-03T20:00:00Z | Tue 2026-11-03 15:00 | https://www.youtube.com/shorts/CmFaZq12F6c |
| 106 | `MW_RACE_3D_S072` | race25d | UPLOADED_SCHEDULED 2026-11-04T20:00:00Z | Wed 2026-11-04 15:00 | https://www.youtube.com/shorts/yEIw_K4Fswo |
| 107 | `MW_RACE_3D_S217` | race25d | UPLOADED_SCHEDULED 2026-11-05T20:00:00Z | Thu 2026-11-05 15:00 | https://www.youtube.com/shorts/GWJc_r7ZF-Q |
| 108 | `MW_RACE_3D_S088` | race25d | UPLOADED_SCHEDULED 2026-11-06T20:00:00Z | Fri 2026-11-06 15:00 | https://www.youtube.com/shorts/MTlsgscsj3Q |
| 109 | `MW_RACE_3D_S108` | race25d | UPLOADED_SCHEDULED 2026-11-07T20:00:00Z | Sat 2026-11-07 15:00 | https://www.youtube.com/shorts/NJk3DdYJBmo |
| 110 | `MW_SMASH_3D_S062_R2` | smash25d | UPLOADED_SCHEDULED 2026-11-05T00:00:00Z | Wed 2026-11-04 19:00 | https://www.youtube.com/shorts/UTVc7gPmdkI |
| 111 | `MW_SMASH_3D_S043_R2` | smash25d | UPLOADED_SCHEDULED 2026-11-06T00:00:00Z | Thu 2026-11-05 19:00 | https://www.youtube.com/shorts/_VvjsGfjf0s |
| 112 | `MW_SMASH_3D_S039_R2` | smash25d | UPLOADED_SCHEDULED 2026-11-07T00:00:00Z | Fri 2026-11-06 19:00 | https://www.youtube.com/shorts/TK2avDRy0aM |
| 113 | `MW_BUMPS_3D_S040` | bumps | UPLOADED_SCHEDULED 2026-11-06T16:00:00Z | Fri 2026-11-06 11:00 | https://www.youtube.com/shorts/M-eAqay4M4Q |
| 114 | `MW_POTHOLES_3D_S041` | potholes | UPLOADED_SCHEDULED 2026-11-07T16:00:00Z | Sat 2026-11-07 11:00 | https://www.youtube.com/shorts/mzSJunAcKWU |
| 115 | `MW_LAVA_3D_S043` | lava | UPLOADED_SCHEDULED 2026-11-08T16:00:00Z | Sun 2026-11-08 11:00 | https://www.youtube.com/shorts/W5fQ0Cj2Abs |
| 116 | `MW_POTHOLES_3D_S124` | potholes | DELETED_FROM_YOUTUBE | Mon 2026-11-09 11:00 | https://www.youtube.com/shorts/sFB6TsArNw0 |
| 117 | `MW_SPLASH_3D_S121` | splash | UPLOADED_SCHEDULED 2026-11-11T16:00:00Z | Tue 2026-11-10 11:00 | https://www.youtube.com/shorts/tjQbP65Qmew |
| 118 | `MW_RACE_3D_S237` | race25d | UPLOADED_SCHEDULED 2026-11-08T20:00:00Z | Sun 2026-11-08 15:00 | https://www.youtube.com/shorts/FfqULpJd2cA |
| 119 | `MW_RACE_3D_S379` | race25d | UPLOADED_SCHEDULED 2026-11-09T20:00:00Z | Mon 2026-11-09 15:00 | https://www.youtube.com/shorts/HrtpeinSfxY |
| 120 | `MW_RACE_3D_S381` | race25d | UPLOADED_SCHEDULED 2026-11-10T20:00:00Z | Tue 2026-11-10 15:00 | https://www.youtube.com/shorts/IemgtFt_1Ts |
| 121 | `MW_RACE_3D_S528` | race25d | UPLOADED_SCHEDULED 2026-11-11T20:00:00Z | Wed 2026-11-11 15:00 | https://www.youtube.com/shorts/xQLXPQbK73Q |
| 122 | `MW_SMASH_3D_S048` | smash25d | UPLOADED_SCHEDULED 2026-11-09T00:00:00Z | Sun 2026-11-08 19:00 | https://www.youtube.com/shorts/f1yKrndR86w |
| 123 | `MW_SMASH_3D_S073` | smash25d | UPLOADED_SCHEDULED 2026-11-10T00:00:00Z | Mon 2026-11-09 19:00 | https://www.youtube.com/shorts/1hpNM4IhFno |
| 124 | `MW_SMASH_3D_S104` | smash25d | UPLOADED_SCHEDULED 2026-11-11T00:00:00Z | Tue 2026-11-10 19:00 | https://www.youtube.com/shorts/vWLM-GWwbwI |
| 125 | `MW_SMASH_3D_S109` | smash25d | UPLOADED_SCHEDULED 2026-11-12T00:00:00Z | Wed 2026-11-11 19:00 | https://www.youtube.com/shorts/-bzDMtN-75s |
| 126 | `MW_SMASH_3D_S140` | smash25d | UPLOADED_SCHEDULED 2026-11-13T00:00:00Z | Thu 2026-11-12 19:00 | https://www.youtube.com/shorts/1U2YEYgAjyg |
| 127 | `MW_LAVA_POTHOLES_3D_S136` | lava_potholes | UPLOADED_SCHEDULED 2026-11-11T16:00:00Z | Wed 2026-11-11 11:00 | https://www.youtube.com/shorts/JCOH6N2Jv_o |
| 128 | `MW_SPLASH_3D_S161` | splash | UPLOADED_SCHEDULED 2026-11-12T16:00:00Z | Thu 2026-11-12 11:00 | https://www.youtube.com/shorts/zQnxW07Cbak |
| 129 | `MW_POTHOLES_3D_S849` | potholes | UPLOADED_SCHEDULED 2026-11-13T16:00:00Z | Fri 2026-11-13 11:00 | https://www.youtube.com/shorts/7xGYkU1uEGc |
| 130 | `MW_BUMPS_3D_S164` | bumps | UPLOADED_SCHEDULED 2026-11-14T16:00:00Z | Sat 2026-11-14 11:00 | https://www.youtube.com/shorts/YtwS4YoMwZs |
| 131 | `MW_LAVA_3D_S162` | lava | UPLOADED_SCHEDULED 2026-11-15T16:00:00Z | Sun 2026-11-15 11:00 | https://www.youtube.com/shorts/laCB4xlIu-M |
| 132 | `MW_SMASH_3D_S194` | smash25d | UPLOADED_SCHEDULED 2026-11-14T00:00:00Z | Fri 2026-11-13 19:00 | https://www.youtube.com/shorts/KpP109__t9Q |
| 133 | `MW_SMASH_3D_S256` | smash25d | UPLOADED_SCHEDULED 2026-11-15T00:00:00Z | Sat 2026-11-14 19:00 | https://www.youtube.com/shorts/ng9Fic1XM5Q |
| 134 | `MW_SMASH_3D_S193` | smash25d | UPLOADED_SCHEDULED 2026-11-16T00:00:00Z | Sun 2026-11-15 19:00 | https://www.youtube.com/shorts/M6kk-Tp_JTM |
| 135 | `MW_SMASH_3D_S187` | smash25d | UPLOADED_SCHEDULED 2026-11-17T00:00:00Z | Mon 2026-11-16 19:00 | https://www.youtube.com/shorts/90Go5Eq3mOw |
| 136 | `MW_RACE_3D_S640` | race25d | UPLOADED_SCHEDULED 2026-11-12T20:00:00Z | Thu 2026-11-12 15:00 | https://www.youtube.com/shorts/J4qistPtNXw |
| 137 | `MW_RACE_3D_S743` | race25d | UPLOADED_SCHEDULED 2026-11-13T20:00:00Z | Fri 2026-11-13 15:00 | https://www.youtube.com/shorts/0sTqfnXpmCE |
| 138 | `MW_RACE_3D_S1153` | race25d | UPLOADED_SCHEDULED 2026-11-14T20:00:00Z | Sat 2026-11-14 15:00 | https://www.youtube.com/shorts/OSrDOW8KXY8 |
| 139 | `MW_RACE_3D_S536` | race25d | UPLOADED_SCHEDULED 2026-11-15T20:00:00Z | Sun 2026-11-15 15:00 | https://www.youtube.com/shorts/_rbjJiRv478 |
| 140 | `MW_RACE_3D_S539` | race25d | UPLOADED_SCHEDULED 2026-11-16T20:00:00Z | Mon 2026-11-16 15:00 | https://www.youtube.com/shorts/k31g03Xaq08 |
| 141 | `MW_RACE_3D_S766` | race25d | UPLOADED_SCHEDULED 2026-11-17T20:00:00Z | Tue 2026-11-17 15:00 | https://www.youtube.com/shorts/5j6JdaQ53Jo |
| 142 | `MW_SMASH_3D_S292` | smash25d | UPLOADED_SCHEDULED 2026-11-18T00:00:00Z | Tue 2026-11-17 19:00 | https://www.youtube.com/shorts/rQjKDfHSOkk |
| 143 | `MW_SPLASH_3D_S2110` | splash | UPLOADED_SCHEDULED 2026-11-17T16:00:00Z | Tue 2026-11-17 11:00 | https://www.youtube.com/shorts/3Ngl7BZMMog |
| 144 | `MW_RACE_3D_S761` | race25d | UPLOADED_SCHEDULED 2026-11-18T20:00:00Z | Wed 2026-11-18 15:00 | https://www.youtube.com/shorts/m_GvJYYVf4A |
| 145 | `MW_SMASH_3D_S335` | smash25d | UPLOADED_SCHEDULED 2026-11-19T00:00:00Z | Wed 2026-11-18 19:00 | https://www.youtube.com/shorts/6cc3xogGOn0 |
| 146 | `MW_BUMPS_3D_S2003` | bumps | UPLOADED_SCHEDULED 2026-11-18T16:00:00Z | Wed 2026-11-18 11:00 | https://www.youtube.com/shorts/h-zoOU3A3sM |
| 147 | `MW_RACE_3D_S872` | race25d | UPLOADED_SCHEDULED 2026-11-19T20:00:00Z | Thu 2026-11-19 15:00 | https://www.youtube.com/shorts/puwbkwcIFxY |
| 148 | `MW_SMASH_3D_S293` | smash25d | UPLOADED_SCHEDULED 2026-11-20T00:00:00Z | Thu 2026-11-19 19:00 | https://www.youtube.com/shorts/y8zUwlsP1Rk |
| 149 | `MW_SPLASH_3D_S2100` | splash | UPLOADED_SCHEDULED 2026-11-19T16:00:00Z | Thu 2026-11-19 11:00 | https://www.youtube.com/shorts/8-MnXZGhuWY |
| 150 | `MW_RACE_3D_S776` | race25d | UPLOADED_SCHEDULED 2026-11-20T20:00:00Z | Fri 2026-11-20 15:00 | https://www.youtube.com/shorts/cs67P2RSRl4 |
| 151 | `MW_SMASH_3D_S407` | smash25d | UPLOADED_SCHEDULED 2026-11-21T00:00:00Z | Fri 2026-11-20 19:00 | https://www.youtube.com/shorts/oKO-fIaFP3k |
| 152 | `MW_BUMPS_3D_S2101` | bumps | UPLOADED_SCHEDULED 2026-11-20T16:00:00Z | Fri 2026-11-20 11:00 | https://www.youtube.com/shorts/5WLEFngv9wU |
| 153 | `MW_RACE_3D_S816` | race25d | UPLOADED_SCHEDULED 2026-11-21T20:00:00Z | Sat 2026-11-21 15:00 | https://www.youtube.com/shorts/Z0pONNH4gOI |
| 154 | `MW_SMASH_3D_S298` | smash25d | UPLOADED_SCHEDULED 2026-11-22T00:00:00Z | Sat 2026-11-21 19:00 | https://www.youtube.com/shorts/74uYD8gkB-0 |
| 155 | `MW_SPLASH_3D_S2103` | splash | UPLOADED_SCHEDULED 2026-11-21T16:00:00Z | Sat 2026-11-21 11:00 | https://www.youtube.com/shorts/sKHKsb7C_SQ |
| 156 | `MW_RACE_3D_S787` | race25d | UPLOADED_SCHEDULED 2026-11-22T20:00:00Z | Sun 2026-11-22 15:00 | https://www.youtube.com/shorts/0kW8KxLWHxs |
| 157 | `MW_SMASH_3D_S342` | smash25d | UPLOADED_SCHEDULED 2026-11-23T00:00:00Z | Sun 2026-11-22 19:00 | https://www.youtube.com/shorts/YDpVqiqW5ug |
| 158 | `MW_SPLASH_3D_S2000` | splash | UPLOADED_SCHEDULED 2026-11-22T16:00:00Z | Sun 2026-11-22 11:00 | https://www.youtube.com/shorts/sn3DebpVswE |
| 159 | `MW_RACE_3D_S817` | race25d | UPLOADED_SCHEDULED 2026-11-23T20:00:00Z | Mon 2026-11-23 15:00 | https://www.youtube.com/shorts/Uj5eDxXamQc |
| 160 | `MW_SMASH_3D_S396` | smash25d | UPLOADED_SCHEDULED 2026-11-24T00:00:00Z | Mon 2026-11-23 19:00 | https://www.youtube.com/shorts/Oc8UgPw-yvA |
| 161 | `MW_BUMPS_3D_S2111` | bumps | UPLOADED_SCHEDULED 2026-11-24T16:00:00Z | Tue 2026-11-24 11:00 | https://www.youtube.com/shorts/_m7fUkwtKeQ |
| 162 | `MW_RACE_3D_S943` | race25d | UPLOADED_SCHEDULED 2026-11-24T20:00:00Z | Tue 2026-11-24 15:00 | https://www.youtube.com/shorts/lY9yL_99G4Q |
| 163 | `MW_SMASH_3D_S422` | smash25d | UPLOADED_SCHEDULED 2026-11-25T00:00:00Z | Tue 2026-11-24 19:00 | https://www.youtube.com/shorts/gokPi-MgFUg |
| 164 | `MW_SPLASH_3D_S2115` | splash | UPLOADED_SCHEDULED 2026-11-25T16:00:00Z | Wed 2026-11-25 11:00 | https://www.youtube.com/shorts/jNA3NCNx5GI |
| 165 | `MW_RACE_3D_S925` | race25d | UPLOADED_SCHEDULED 2026-11-25T20:00:00Z | Wed 2026-11-25 15:00 | https://www.youtube.com/shorts/WV0WqGxQHb4 |
| 166 | `MW_SMASH_3D_S427` | smash25d | UPLOADED_SCHEDULED 2026-11-26T00:00:00Z | Wed 2026-11-25 19:00 | https://www.youtube.com/shorts/CU68r0HGT3U |
| 167 | `MW_SPLASH_3D_S2124` | splash | UPLOADED_SCHEDULED 2026-11-26T16:00:00Z | Thu 2026-11-26 11:00 | https://www.youtube.com/shorts/TSDOuSm4BZg |
| 168 | `MW_RACE_3D_S974` | race25d | UPLOADED_SCHEDULED 2026-11-26T20:00:00Z | Thu 2026-11-26 15:00 | https://www.youtube.com/shorts/z7teVyXuRwM |
| 169 | `MW_SMASH_3D_S433` | smash25d | UPLOADED_SCHEDULED 2026-11-27T00:00:00Z | Thu 2026-11-26 19:00 | https://www.youtube.com/shorts/qLs84UbfVqs |
| 170 | `MW_SPLASH_3D_S2160` | splash | UPLOADED_SCHEDULED 2026-11-27T16:00:00Z | Fri 2026-11-27 11:00 | https://www.youtube.com/shorts/7R0UVh3TPOU |
| 171 | `MW_RACE_3D_S1023` | race25d | UPLOADED_SCHEDULED 2026-11-27T20:00:00Z | Fri 2026-11-27 15:00 | https://www.youtube.com/shorts/k8WrFtJXPBE |
| 172 | `MW_SMASH_3D_S435` | smash25d | UPLOADED_SCHEDULED 2026-11-28T00:00:00Z | Fri 2026-11-27 19:00 | https://www.youtube.com/shorts/Ae0gYVD1FqE |
| 173 | `MW_BUMPS_3D_S2112` | bumps | UPLOADED_SCHEDULED 2026-11-28T16:00:00Z | Sat 2026-11-28 11:00 | https://www.youtube.com/shorts/r70Ueo7SYq0 |
| 174 | `MW_RACE_3D_S929` | race25d | UPLOADED_SCHEDULED 2026-11-28T20:00:00Z | Sat 2026-11-28 15:00 | https://www.youtube.com/shorts/ZAnH4Hsi_5s |
| 175 | `MW_SMASH_3D_S556` | smash25d | UPLOADED_SCHEDULED 2026-11-29T00:00:00Z | Sat 2026-11-28 19:00 | https://www.youtube.com/shorts/nZtJx56cDKI |
| 176 | `MW_SPLASH_3D_S2117` | splash | UPLOADED_SCHEDULED 2026-11-29T16:00:00Z | Sun 2026-11-29 11:00 | https://www.youtube.com/shorts/yfq9VtiDAE4 |
| 177 | `MW_RACE_3D_S965` | race25d | UPLOADED_SCHEDULED 2026-11-29T20:00:00Z | Sun 2026-11-29 15:00 | https://www.youtube.com/shorts/V4x235mecdQ |
| 178 | `MW_SMASH_3D_S425` | smash25d | UPLOADED_SCHEDULED 2026-11-30T00:00:00Z | Sun 2026-11-29 19:00 | https://www.youtube.com/shorts/1g5gBfPPbMc |
| 179 | `MW_RACE_3D_S1009` | race25d | UPLOADED_SCHEDULED 2026-11-30T20:00:00Z | Mon 2026-11-30 15:00 | https://www.youtube.com/shorts/P-Nphfrm9ug |
| 180 | `MW_SMASH_3D_S436` | smash25d | UPLOADED_SCHEDULED 2026-12-01T00:00:00Z | Mon 2026-11-30 19:00 | https://www.youtube.com/shorts/ZKE023C4M4U |
| 181 | `SIM_DUNGEON_V2_S039` | dungeon | UPLOADED_SCHEDULED 2026-12-07T16:00:00Z | Mon 2026-12-07 11:00 | https://www.youtube.com/shorts/zgUurddCSrw |
| 182 | `MW_SMASH_3D_S5019_R7` | smash25d | UPLOADED_SCHEDULED 2026-12-02T00:00:00Z | Tue 2026-12-01 19:00 | https://www.youtube.com/shorts/B3PvTz1H3Jc |
| 183 | `MW_BUMPS_3D_S2219_R4` | bumps | UPLOADED_SCHEDULED 2026-12-01T16:00:00Z | Tue 2026-12-01 11:00 | https://www.youtube.com/shorts/l_HIJFBogkg |
| 184 | `MW_RACE_3D_S1414_R4` | race25d | UPLOADED_SCHEDULED 2026-12-01T20:00:00Z | Tue 2026-12-01 15:00 | https://www.youtube.com/shorts/RY6EndVfIFY |
| 185 | `MW_SPLASH_3D_S2202_R4` | splash | UPLOADED_SCHEDULED 2026-12-02T16:00:00Z | Wed 2026-12-02 11:00 | https://www.youtube.com/shorts/uUcN0Dic-IQ |
| 186 | `MW_RACE_3D_S1178_R3` | race25d | UPLOADED_SCHEDULED 2026-12-02T20:00:00Z | Wed 2026-12-02 15:00 | https://www.youtube.com/shorts/5NSGHZq_v9k |
| 187 | `MW_SMASH_3D_S715_R6` | smash25d | UPLOADED_SCHEDULED 2026-12-03T00:00:00Z | Wed 2026-12-02 19:00 | https://www.youtube.com/shorts/NuxmaKrgJGs |
| 188 | `MW_SPLASH_3D_S2203_R4` | splash | UPLOADED_SCHEDULED 2026-12-03T16:00:00Z | Thu 2026-12-03 11:00 | https://www.youtube.com/shorts/o-S44w0Psh4 |
| 189 | `MW_RACE_3D_S1172_R3` | race25d | UPLOADED_SCHEDULED 2026-12-03T20:00:00Z | Thu 2026-12-03 15:00 | https://www.youtube.com/shorts/gsXmrJZItng |
| 190 | `MW_SMASH_3D_S955_R6` | smash25d | UPLOADED_SCHEDULED 2026-12-04T00:00:00Z | Thu 2026-12-03 19:00 | https://www.youtube.com/shorts/9_PLzqxD2TU |
| 191 | `MW_SPLASH_3D_S2206_R4` | splash | UPLOADED_SCHEDULED 2026-12-04T16:00:00Z | Fri 2026-12-04 11:00 | https://www.youtube.com/shorts/AV5OTCzkyPY |
| 192 | `MW_RACE_3D_S1323_R4` | race25d | UPLOADED_SCHEDULED 2026-12-04T20:00:00Z | Fri 2026-12-04 15:00 | https://www.youtube.com/shorts/8vp943JOMTs |
| 193 | `MW_SMASH_3D_S947_R6` | smash25d | UPLOADED_SCHEDULED 2026-12-05T00:00:00Z | Fri 2026-12-04 19:00 | https://www.youtube.com/shorts/xZEx1AzJdCU |
| 194 | `MW_BUMPS_3D_S2216_R4` | bumps | UPLOADED_SCHEDULED 2026-12-05T16:00:00Z | Sat 2026-12-05 11:00 | https://www.youtube.com/shorts/qA0sndEy-O4 |
| 195 | `MW_RACE_3D_S1157_R3` | race25d | UPLOADED_SCHEDULED 2026-12-05T20:00:00Z | Sat 2026-12-05 15:00 | https://www.youtube.com/shorts/CJtcIS1c8oQ |
| 196 | `MW_SMASH_3D_S1129_R6` | smash25d | UPLOADED_SCHEDULED 2026-12-06T00:00:00Z | Sat 2026-12-05 19:00 | https://www.youtube.com/shorts/Ia6rDYpLepE |
| 197 | `MW_SPLASH_3D_S2205_R4` | splash | UPLOADED_SCHEDULED 2026-12-06T16:00:00Z | Sun 2026-12-06 11:00 | https://www.youtube.com/shorts/Daqd7QtTb8Q |
| 198 | `MW_RACE_3D_S1451_R3` | race25d | UPLOADED_SCHEDULED 2026-12-06T20:00:00Z | Sun 2026-12-06 15:00 | https://www.youtube.com/shorts/fUnYS3-a0WA |
| 199 | `MW_SMASH_3D_S654_R6` | smash25d | UPLOADED_SCHEDULED 2026-12-07T00:00:00Z | Sun 2026-12-06 19:00 | https://www.youtube.com/shorts/dqCkAt67xA0 |
| 200 | `MW_RACE_3D_S1301_R3` | race25d | UPLOADED_SCHEDULED 2026-12-07T20:00:00Z | Mon 2026-12-07 15:00 | https://www.youtube.com/shorts/oxhIwhV0rGY |
| 201 | `MW_SMASH_3D_S662_R6` | smash25d | UPLOADED_SCHEDULED 2026-12-08T00:00:00Z | Mon 2026-12-07 19:00 | https://www.youtube.com/shorts/UZg1D3A_YF4 |
| 202 | `MW_SMASH_3D_S5041_R5` | smash25d | UPLOADED_SCHEDULED 2026-12-09T00:00:00Z | Tue 2026-12-08 19:00 | https://www.youtube.com/shorts/mTzpxogFRmo |
| 203 | `MW_PENDULUM_3D_S022` | pendulum | UPLOADED_SCHEDULED 2026-12-08T20:00:00Z | Tue 2026-12-08 15:00 | https://www.youtube.com/shorts/bEaQc0JDkmY |
| 204 | `MW_DOMINO_3D_S010_R2` | domino | UPLOADED_SCHEDULED 2026-12-09T20:00:00Z | Wed 2026-12-09 15:00 | https://www.youtube.com/shorts/PCel9KVdJwI |
| 205 | `MW_SPLASH_3D_S2450` | splash | UPLOADED_SCHEDULED 2026-12-10T00:00:00Z | Wed 2026-12-09 19:00 | https://www.youtube.com/shorts/t_s1_Qj7QtM |
| 206 | `MW_DUNGEON_3D_S2305` | dungeon | UPLOADED_SCHEDULED 2026-12-10T20:00:00Z | Thu 2026-12-10 15:00 | https://www.youtube.com/shorts/zNs8OccJSRM |
| 207 | `MW_PENDULUM_3D_S284_R3` | pendulum | UPLOADED_SCHEDULED 2026-12-11T00:00:00Z | Thu 2026-12-10 19:00 | https://www.youtube.com/shorts/8Ha1vyFc5sw |
| 208 | `MW_BUMPS_3D_S2224_R3` | bumps | UPLOADED_SCHEDULED 2026-12-11T16:00:00Z | Fri 2026-12-11 11:00 | https://www.youtube.com/shorts/rpphgxIS0fk |
| 209 | `MW_DOMINO_3D_S062_R3` | domino | UPLOADED_SCHEDULED 2026-12-11T20:00:00Z | Fri 2026-12-11 15:00 | https://www.youtube.com/shorts/CIjYStqmb_I |
| 210 | `MW_DUNGEON_3D_S2392_R2` | dungeon | UPLOADED_SCHEDULED 2026-12-12T17:00:00Z | Sat 2026-12-12 12:00 | https://www.youtube.com/shorts/QCK_OjKlWYo |
| 211 | `MW_SPLASH_3D_S2225_R2` | splash | UPLOADED_SCHEDULED 2026-12-12T21:00:00Z | Sat 2026-12-12 16:00 | https://www.youtube.com/shorts/IVd1KaLIof4 |
| 212 | `MW_PENDULUM_3D_S289_R2` | pendulum | UPLOADED_SCHEDULED 2026-12-13T01:00:00Z | Sat 2026-12-12 20:00 | https://www.youtube.com/shorts/T65Qnw6ruyk |
| 213 | `MW_BUMPS_3D_S2307_R2` | bumps | UPLOADED_SCHEDULED 2026-12-13T17:00:00Z | Sun 2026-12-13 12:00 | https://www.youtube.com/shorts/3SNAelVtxk8 |
| 214 | `MW_DOMINO_3D_S207_R2` | domino | UPLOADED_SCHEDULED 2026-12-13T21:00:00Z | Sun 2026-12-13 16:00 | https://www.youtube.com/shorts/iMc6MSWtryE |
| 215 | `MW_DUNGEON_3D_S2440_R2` | dungeon | UPLOADED_SCHEDULED 2026-12-14T17:00:00Z | Mon 2026-12-14 12:00 | https://www.youtube.com/shorts/wGHpQLkqOxY |
| 216 | `MW_PENDULUM_3D_S244_R2` | pendulum | UPLOADED_SCHEDULED 2026-12-14T21:00:00Z | Mon 2026-12-14 16:00 | https://www.youtube.com/shorts/_Peqda20T2M |
| 217 | `MW_SPLASH_3D_S2344_R2` | splash | UPLOADED_SCHEDULED 2026-12-15T01:00:00Z | Mon 2026-12-14 20:00 | https://www.youtube.com/shorts/UFAY9lhU_5I |
| 218 | `MW_RACE_3D_S1454` | race25d | UPLOADED_SCHEDULED 2026-12-08T16:00:00Z | Tue 2026-12-08 11:00 | https://www.youtube.com/shorts/PO_XBH_BqDc |
| 219 | `MW_SMASH_3D_S5757` | smash25d | UPLOADED_SCHEDULED 2026-12-12T01:00:00Z | Fri 2026-12-11 20:00 | https://www.youtube.com/shorts/p-wefyNUEuY |
| 220 | `MW_RACE_3D_S2460_R2` | race25d | UPLOADED_SCHEDULED 2026-12-09T17:00:00Z | Wed 2026-12-09 12:00 | https://www.youtube.com/shorts/AcyvNwjPNC0 |
| 221 | `MW_RACE_3D_S2485` | race25d | UPLOADED_SCHEDULED 2026-12-10T17:00:00Z | Thu 2026-12-10 12:00 | https://www.youtube.com/shorts/ZEQN9cFI5o0 |
| 222 | `MW_SMASH_3D_S7452` | smash25d | UPLOADED_SCHEDULED 2026-12-14T01:00:00Z | Sun 2026-12-13 20:00 | https://www.youtube.com/shorts/-EHoxMmih90 |
| 223 | `MW_BUMPS_3D_S2520_R4` | bumps | UPLOADED_SCHEDULED 2026-12-15T17:00:00Z | Tue 2026-12-15 12:00 | https://www.youtube.com/shorts/-hxaIXuVKb0 |
| 224 | `MW_DOMINO_3D_S312` | domino | UPLOADED_SCHEDULED 2026-12-16T17:00:00Z | Wed 2026-12-16 12:00 | https://www.youtube.com/shorts/303cq1aJKPI |
| 225 | `MW_PENDULUM_3D_S445` | pendulum | UPLOADED_SCHEDULED 2026-12-17T17:00:00Z | Thu 2026-12-17 12:00 | https://www.youtube.com/shorts/ykhT1vjSpuc |
| 226 | `MW_SPLASH_3D_S2714` | splash | UPLOADED_SCHEDULED 2026-12-18T17:00:00Z | Fri 2026-12-18 12:00 | https://www.youtube.com/shorts/L7J27RWSZjM |
| 227 | `MW_BUMPS_3D_S2701` | bumps | UPLOADED_SCHEDULED 2026-12-19T17:00:00Z | Sat 2026-12-19 12:00 | https://www.youtube.com/shorts/XKSHAWLVcIU |
| 228 | `MW_SPLASH_3D_S2802` | splash | UPLOADED_SCHEDULED 2026-12-20T17:00:00Z | Sun 2026-12-20 12:00 | https://www.youtube.com/shorts/WnwOU7AOgm4 |
| 229 | `MW_PENDULUM_3D_S469` | pendulum | UPLOADED_SCHEDULED 2026-12-21T17:00:00Z | Mon 2026-12-21 12:00 | https://www.youtube.com/shorts/FIJZMwPljvI |
| 230 | `MW_DUNGEON_3D_S2715` | dungeon | UPLOADED_SCHEDULED 2026-12-22T17:00:00Z | Tue 2026-12-22 12:00 | https://www.youtube.com/shorts/yD9iHco7zuA |
| 231 | `MW_SMASH_3D_S9111` | smash25d | UPLOADED_SCHEDULED 2026-12-16T01:00:00Z | Tue 2026-12-15 20:00 | https://www.youtube.com/shorts/eECmKduAkkw |
| 232 | `MW_SMASH_3D_S8869` | smash25d | UPLOADED_SCHEDULED 2026-12-21T01:00:00Z | Sun 2026-12-20 20:00 | https://www.youtube.com/shorts/vCE7FJ8W0mU |
| 233 | `MW_SMASH_3D_S8650` | smash25d | UPLOADED_SCHEDULED 2026-12-23T01:00:00Z | Tue 2026-12-22 20:00 | https://www.youtube.com/shorts/FQ5tyNG27HM |
| 234 | `MW_RACE_3D_S2693_R2` | race25d | UPLOADED_SCHEDULED 2026-12-15T21:00:00Z | Tue 2026-12-15 16:00 | https://www.youtube.com/shorts/VTffgBE_3P8 |
| 235 | `MW_RACE_3D_S2854_R2` | race25d | UPLOADED_SCHEDULED 2026-12-16T21:00:00Z | Wed 2026-12-16 16:00 | https://www.youtube.com/shorts/926gCtnl0Qg |
| 236 | `MW_RACE_3D_S2583_R2` | race25d | UPLOADED_SCHEDULED 2026-12-22T21:00:00Z | Tue 2026-12-22 16:00 | https://www.youtube.com/shorts/NfuHpllhzuM |
| 237 | `MW_SMASH_3D_S8661` | smash25d | UPLOADED_SCHEDULED 2026-12-17T01:00:00Z | Wed 2026-12-16 20:00 | https://www.youtube.com/shorts/SeYXy2Axosw |
| 238 | `MW_SMASH_3D_S8779` | smash25d | UPLOADED_SCHEDULED 2026-12-18T01:00:00Z | Thu 2026-12-17 20:00 | https://www.youtube.com/shorts/_P8cFYt39PY |
| 239 | `MW_SMASH_3D_S8905` | smash25d | UPLOADED_SCHEDULED 2026-12-19T01:00:00Z | Fri 2026-12-18 20:00 | https://www.youtube.com/shorts/akgsBZZVw4s |
| 240 | `MW_SMASH_3D_S8797` | smash25d | UPLOADED_SCHEDULED 2026-12-20T01:00:00Z | Sat 2026-12-19 20:00 | https://www.youtube.com/shorts/AZc6zcAnIq4 |
| 241 | `MW_SMASH_3D_S8732` | smash25d | UPLOADED_SCHEDULED 2026-12-22T01:00:00Z | Mon 2026-12-21 20:00 | https://www.youtube.com/shorts/mHq0GW2OUQs |
| 242 | `MW_RACE_3D_S2525_R2` | race25d | UPLOADED_SCHEDULED 2026-12-17T21:00:00Z | Thu 2026-12-17 16:00 | https://www.youtube.com/shorts/DGSpBOgrq0o |
| 243 | `MW_RACE_3D_S2488_R2` | race25d | UPLOADED_SCHEDULED 2026-12-18T21:00:00Z | Fri 2026-12-18 16:00 | https://www.youtube.com/shorts/ZFkSdJIxzeA |
| 244 | `MW_RACE_3D_S2551_R2` | race25d | UPLOADED_SCHEDULED 2026-12-19T21:00:00Z | Sat 2026-12-19 16:00 | https://www.youtube.com/shorts/HQ1kk1FF7Ag |
| 245 | `MW_RACE_3D_S2562_R2` | race25d | UPLOADED_SCHEDULED 2026-12-20T21:00:00Z | Sun 2026-12-20 16:00 | https://www.youtube.com/shorts/1fIlzEOcLAs |
| 246 | `MW_RACE_3D_S2502` | race25d | UPLOADED_SCHEDULED 2026-12-21T21:00:00Z | Mon 2026-12-21 16:00 | https://www.youtube.com/shorts/MLKRCxfzyFE |
| 247 | `MW_DOMINO_3D_S603` | domino | UPLOADED_SCHEDULED 2026-12-23T17:00:00Z | Wed 2026-12-23 12:00 | https://www.youtube.com/shorts/zGY3oOPkAQU |
| 248 | `MW_RACE_3D_S3778` | race25d | UPLOADED_SCHEDULED 2026-12-23T21:00:00Z | Wed 2026-12-23 16:00 | https://www.youtube.com/shorts/0r1CgDwe4nw |
| 249 | `MW_SMASH_3D_S10193` | smash25d | UPLOADED_SCHEDULED 2026-12-24T01:00:00Z | Wed 2026-12-23 20:00 | https://www.youtube.com/shorts/EvVBbyde_sc |
| 250 | `MW_BUMPS_3D_S3317` | bumps | UPLOADED_SCHEDULED 2026-12-24T17:00:00Z | Thu 2026-12-24 12:00 | https://www.youtube.com/shorts/L9jQD3by7x8 |
| 251 | `MW_RACE_3D_S3995` | race25d | UPLOADED_SCHEDULED 2026-12-24T21:00:00Z | Thu 2026-12-24 16:00 | https://www.youtube.com/shorts/o8DdlsUwZyg |
| 252 | `MW_SMASH_3D_S10002` | smash25d | UPLOADED_SCHEDULED 2026-12-25T01:00:00Z | Thu 2026-12-24 20:00 | https://www.youtube.com/shorts/f_3Ttn4Ir_M |
| 253 | `MW_SPLASH_3D_S3236` | splash | UPLOADED_SCHEDULED 2026-12-25T17:00:00Z | Fri 2026-12-25 12:00 | https://www.youtube.com/shorts/0VlegO2XcIM |
| 254 | `MW_RACE_3D_S4035` | race25d | UPLOADED_SCHEDULED 2026-12-25T21:00:00Z | Fri 2026-12-25 16:00 | https://www.youtube.com/shorts/yPuj1mOY8ZQ |
| 255 | `MW_SMASH_3D_S9872` | smash25d | UPLOADED_SCHEDULED 2026-12-26T01:00:00Z | Fri 2026-12-25 20:00 | https://www.youtube.com/shorts/Zs3y4MjVQ50 |
| 256 | `MW_PENDULUM_3D_S717` | pendulum | UPLOADED_SCHEDULED 2026-12-26T17:00:00Z | Sat 2026-12-26 12:00 | https://www.youtube.com/shorts/DsjG0DnXdis |
| 257 | `MW_RACE_3D_S3693` | race25d | UPLOADED_SCHEDULED 2026-12-26T21:00:00Z | Sat 2026-12-26 16:00 | https://www.youtube.com/shorts/BAiYXiT6c3g |
| 258 | `MW_SMASH_3D_S10131` | smash25d | UPLOADED_SCHEDULED 2026-12-27T01:00:00Z | Sat 2026-12-26 20:00 | https://www.youtube.com/shorts/4vkEl10mEOw |
| 259 | `MW_DOMINO_3D_S664` | domino | UPLOADED_SCHEDULED 2026-12-27T17:00:00Z | Sun 2026-12-27 12:00 | https://www.youtube.com/shorts/2Jxe3eoHs4s |
| 260 | `MW_RACE_3D_S3699` | race25d | UPLOADED_SCHEDULED 2026-12-27T21:00:00Z | Sun 2026-12-27 16:00 | https://www.youtube.com/shorts/HD4hqG2hKg8 |
| 261 | `MW_SMASH_3D_S10648` | smash25d | UPLOADED_SCHEDULED 2026-12-28T01:00:00Z | Sun 2026-12-27 20:00 | https://www.youtube.com/shorts/kIdDaUg2taw |
| 262 | `MW_BUMPS_3D_S3269` | bumps | UPLOADED_SCHEDULED 2026-12-28T17:00:00Z | Mon 2026-12-28 12:00 | https://www.youtube.com/shorts/uSby8d6bqMk |
| 263 | `MW_RACE_3D_S3686` | race25d | UPLOADED_SCHEDULED 2026-12-28T21:00:00Z | Mon 2026-12-28 16:00 | https://www.youtube.com/shorts/i1NURCPY-NI |
| 264 | `MW_SMASH_3D_S9873` | smash25d | UPLOADED_SCHEDULED 2026-12-29T01:00:00Z | Mon 2026-12-28 20:00 | https://www.youtube.com/shorts/Ye4HkeJPd_Y |
| 265 | `MW_SPLASH_3D_S3281` | splash | UPLOADED_SCHEDULED 2026-12-29T17:00:00Z | Tue 2026-12-29 12:00 | https://www.youtube.com/shorts/sjbOJuXTz2c |
| 266 | `MW_RACE_3D_S3818` | race25d | UPLOADED_SCHEDULED 2026-12-29T21:00:00Z | Tue 2026-12-29 16:00 | https://www.youtube.com/shorts/WL7YWExejH4 |
| 267 | `MW_SMASH_3D_S10153` | smash25d | UPLOADED_PRIVATE | Tue 2026-12-29 20:00 | https://www.youtube.com/shorts/0c5hM4kt6Wo |
| 268 | `MW_PENDULUM_3D_S813` | pendulum | UPLOADED_PRIVATE | Wed 2026-12-30 12:00 | https://www.youtube.com/shorts/dIcaHiFk-Ak |
| 269 | `MW_RACE_3D_S3768` | race25d | UPLOADED_PRIVATE | Wed 2026-12-30 16:00 | https://www.youtube.com/shorts/b2c5aeRqJ_k |
| 270 | `MW_SMASH_3D_S10047` | smash25d | UPLOADED_PRIVATE | Wed 2026-12-30 20:00 | https://www.youtube.com/shorts/AakzAI_aW5o |
| 271 | `MW_DOMINO_3D_S748` | domino | UPLOADED_PRIVATE | Thu 2026-12-31 12:00 | https://www.youtube.com/shorts/tmKwd8OikfY |
| 272 | `MW_RACE_3D_S3831` | race25d | UPLOADED_PRIVATE | Thu 2026-12-31 16:00 | https://www.youtube.com/shorts/6Ny_-AuAhIs |
| 273 | `MW_SMASH_3D_S11185` | smash25d | UPLOADED_PRIVATE | Thu 2026-12-31 20:00 | https://www.youtube.com/shorts/t_72lbe4jbk |
| 274 | `MW_STORY_3D_S2512` | story3d | UPLOADED_SCHEDULED 2026-12-26T19:00:00Z | Sat 2026-12-26 14:00 | https://www.youtube.com/shorts/985stcV0PZc |
| 275 | `MW_STORY_3D_S3106` | story3d | UPLOADED_SCHEDULED 2026-12-30T19:00:00Z | Wed 2026-12-30 14:00 | https://www.youtube.com/shorts/1OmQWTplmWI |
| 276 | `MW_STORY_3D_S3120` | story3d | UPLOADED_SCHEDULED 2026-12-31T19:00:00Z | Thu 2026-12-31 14:00 | https://www.youtube.com/shorts/pfJAgRL51hM |
| 277 | `MW_STORY_3D_S3103` | story3d | UPLOADED_SCHEDULED 2027-01-01T19:00:00Z | Fri 2027-01-01 14:00 | https://www.youtube.com/shorts/RKgIS4V2JHw |
| 278 | `MW_STORY_3D_S3102` | story3d | UPLOADED_SCHEDULED 2027-01-02T19:00:00Z | Sat 2027-01-02 14:00 | https://www.youtube.com/shorts/YnEf6PIbZf8 |
| 279 | `MW_STORY_3D_S3107` | story3d | UPLOADED_SCHEDULED 2027-01-03T19:00:00Z | Sun 2027-01-03 14:00 | https://www.youtube.com/shorts/LwtBWV_zCJg |
| 280 | `MW_STORY_3D_S3112` | story3d | UPLOADED_SCHEDULED 2027-01-04T19:00:00Z | Mon 2027-01-04 14:00 | https://www.youtube.com/shorts/RS5fYLfC3LE |
| 281 | `MW_STORY_3D_S3105` | story3d | UPLOADED_SCHEDULED 2027-01-05T19:00:00Z | Tue 2027-01-05 14:00 | https://www.youtube.com/shorts/NHTuEsP6dQQ |
| 282 | `MW_STORY_3D_S3104` | story3d | UPLOADED_SCHEDULED 2027-01-06T19:00:00Z | Wed 2027-01-06 14:00 | https://www.youtube.com/shorts/pFBgGi85dKk |
| 283 | `MW_STORY_3D_S3116` | story3d | UPLOADED_SCHEDULED 2027-01-07T19:00:00Z | Thu 2027-01-07 14:00 | https://www.youtube.com/shorts/-IcXYaiWz0w |
| 284 | `MW_STORY_3D_S3115` | story3d | UPLOADED_SCHEDULED 2027-01-08T19:00:00Z | Fri 2027-01-08 14:00 | https://www.youtube.com/shorts/ZGTVc6luaUs |
| 285 | `MW_STORY_3D_S3118` | story3d | UPLOADED_SCHEDULED 2027-01-09T19:00:00Z | Sat 2027-01-09 14:00 | https://www.youtube.com/shorts/MsIMPQTbQiw |
| 286 | `MW_STORY_3D_S3111` | story3d | UPLOADED_SCHEDULED 2027-01-10T19:00:00Z | Sun 2027-01-10 14:00 | https://www.youtube.com/shorts/_cRDQ9odjRA |
| 287 | `MW_STORY_3D_S3119` | story3d | APPROVED | Mon 2027-01-11 14:00 |  |
| 288 | `MW_STORY_3D_S3113` | story3d | APPROVED | Tue 2027-01-12 14:00 |  |
| 289 | `MW_STORY_3D_S3110` | story3d | APPROVED | Wed 2027-01-13 14:00 |  |
| 290 | `MW_STORY_3D_S3101` | story3d | APPROVED | Thu 2027-01-14 14:00 |  |
| 291 | `MW_STORY_3D_S3108` | story3d | APPROVED | Fri 2027-01-15 14:00 |  |
| 292 | `MW_STORY_3D_S3109` | story3d | APPROVED | Sat 2027-01-16 14:00 |  |
| 293 | `MW_STORY_3D_S3121` | story3d | APPROVED | Sun 2027-01-17 14:00 |  |
| 294 | `MW_STORY_3D_S3117` | story3d | APPROVED | Mon 2027-01-18 14:00 |  |
| 295 | `MW_STORY_3D_S3114` | story3d | APPROVED | Tue 2027-01-19 14:00 |  |
| 296 | `MW_STORY_3D_S3201` | story3d | APPROVED | Wed 2027-01-20 14:00 |  |
| 297 | `MW_STORY_3D_S3202` | story3d | APPROVED | Thu 2027-01-21 14:00 |  |
| 298 | `MW_STORY_3D_S3203` | story3d | APPROVED | Fri 2027-01-22 14:00 |  |
| 299 | `MW_STORY_3D_S3204` | story3d | APPROVED | Sat 2027-01-23 14:00 |  |
| 300 | `MW_STORY_3D_S3205` | story3d | APPROVED | Sun 2027-01-24 14:00 |  |
| 301 | `MW_STORY_3D_S3206` | story3d | APPROVED | Mon 2027-01-25 14:00 |  |
| 302 | `MW_STORY_3D_S3207` | story3d | APPROVED | Tue 2027-01-26 14:00 |  |
| 303 | `MW_STORY_3D_S3208` | story3d | APPROVED | Wed 2027-01-27 14:00 |  |
| 304 | `MW_STORY_3D_S3209` | story3d | APPROVED | Thu 2027-01-28 14:00 |  |
| 305 | `MW_STORY_3D_S3210` | story3d | APPROVED | Fri 2027-01-29 14:00 |  |
| 306 | `MW_STORY_3D_S3211` | story3d | APPROVED | Sat 2027-01-30 14:00 |  |
| 307 | `MW_STORY_3D_S3212` | story3d | APPROVED | Sun 2027-01-31 14:00 |  |
| 308 | `MW_STORY_3D_S3213` | story3d | APPROVED | Mon 2027-02-01 14:00 |  |
| 309 | `MW_STORY_3D_S3214` | story3d | APPROVED | Tue 2027-02-02 14:00 |  |
| 310 | `MW_STORY_3D_S3215` | story3d | APPROVED | Wed 2027-02-03 14:00 |  |
| 311 | `MW_STORY_3D_S3216` | story3d | APPROVED | Thu 2027-02-04 14:00 |  |
| 312 | `MW_STORY_3D_S3217` | story3d | APPROVED | Fri 2027-02-05 14:00 |  |
| 313 | `MW_STORY_3D_S3218` | story3d | APPROVED | Sat 2027-02-06 14:00 |  |
| 314 | `MW_STORY_3D_S3219` | story3d | APPROVED | Sun 2027-02-07 14:00 |  |
| 315 | `MW_STORY_3D_S3220` | story3d | APPROVED | Mon 2027-02-08 14:00 |  |
| 316 | `MW_STORY_3D_S3221` | story3d | APPROVED | Tue 2027-02-09 14:00 |  |
| 1001 | `2026-10-02_story15_e01` | story15 | UPLOADED_SCHEDULED 2026-10-04T17:00:00Z | Sun 2026-10-04 13:00 | https://www.youtube.com/shorts/gAVCxOicZyM |
| 1002 | `2026-10-07_story15_e02` | story15 | UPLOADED_SCHEDULED 2026-10-11T17:00:00Z | Sun 2026-10-11 13:00 | https://www.youtube.com/shorts/SdByNtxACP4 |
| 1003 | `2026-10-23_story15_e03` | story15 | UPLOADED_SCHEDULED 2026-10-25T17:00:00Z | Sun 2026-10-25 13:00 | https://www.youtube.com/shorts/3wtRIEEN4WY |
| 1501 | `2026-10-02_story15_trailer_e01` | story15_trailer | UPLOADED_SCHEDULED 2026-10-03T21:00:00Z | Sat 2026-10-03 17:00 | https://www.youtube.com/shorts/BB8Lr9LwL9g |
| 1502 | `2026-10-07_story15_trailer_e02` | story15_trailer | UPLOADED_SCHEDULED 2026-10-07T12:00:00Z | Wed 2026-10-07 08:00 | https://www.youtube.com/shorts/v4oErNoDW64 |

## Ep. 1 — `SIM_POTHOLES_V2_S001`

- **Judul YouTube:** Cars VS Giant Potholes! Who Survives? 🚗💥 | Ep. 1 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S01/E001_2026-09-30_potholes/SIM_POTHOLES_V2_S001.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S01/E001_2026-09-30_potholes/SIM_POTHOLES_V2_S001.json` · audit: `renders/megawheel_arena/S01/E001_2026-09-30_potholes/SIM_POTHOLES_V2_S001_audit.md`
- **Season / seri / seed:** S01 / potholes / 1
- **Tema / narator:** sunset-clear-beach / en-US-EmmaMultilingualNeural
- **Durasi:** 44.63 s
- **Tokoh dan hasil:** Level 1: Zippy (sports) → pit@obs2+broken; Level 2: Buster (bus) → stuck@obs0; Level 3 (juara): Rocky (monster) → win
- **Status:** UPLOADED_SCHEDULED 2026-10-02T15:00:00Z (approve 2026-09-30)
- **Antrian:** SCHEDULED 2026-10-02T15:00:00Z
- **YouTube:** https://www.youtube.com/shorts/PwlO0ptmi-c

## Ep. 2 — `SIM_BUMPS_V2_S002`

- **Judul YouTube:** Cars VS Giant Speed Bumps! Who Survives? 🚗💥 | Ep. 2 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S01/E002_2026-09-30_bumps/SIM_BUMPS_V2_S002.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S01/E002_2026-09-30_bumps/SIM_BUMPS_V2_S002.json` · audit: `renders/megawheel_arena/S01/E002_2026-09-30_bumps/SIM_BUMPS_V2_S002_audit.md`
- **Season / seri / seed:** S01 / bumps / 2
- **Tema / narator:** night-clear-countryside / en-US-JennyNeural
- **Durasi:** 49.23 s
- **Tokoh dan hasil:** Level 1: Tilly (taxi) → flip@obs3; Level 2: Titan (bigrig) → stuck@obs1; Level 3 (juara): Grizzly (monster2) → win
- **Status:** UPLOADED_SCHEDULED 2026-09-30T19:00:00Z (approve 2026-09-30)
- **Antrian:** SCHEDULED 2026-09-30T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/dVBtbf8Bi_Q

## Ep. 3 — `SIM_POTHOLES_V2_S003`

- **Judul YouTube:** Cars VS Giant Potholes! Who Survives? 🚗💥 | Ep. 3 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S01/E003_2026-09-30_potholes/SIM_POTHOLES_V2_S003.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S01/E003_2026-09-30_potholes/SIM_POTHOLES_V2_S003.json` · audit: `renders/megawheel_arena/S01/E003_2026-09-30_potholes/SIM_POTHOLES_V2_S003_audit.md`
- **Season / seri / seed:** S01 / potholes / 3
- **Tema / narator:** morning-clear-countryside / en-US-AvaMultilingualNeural
- **Durasi:** 46.93 s
- **Tokoh dan hasil:** Level 1: Nitro (f1) → pit@obs2+broken; Level 2: Sprinkles (icecream) → stuck@obs0; Level 3 (juara): Rocky (monster) → win
- **Status:** UPLOADED_SCHEDULED 2026-09-30T23:00:00Z (approve 2026-09-30)
- **Antrian:** SCHEDULED 2026-09-30T23:00:00Z
- **YouTube:** https://www.youtube.com/shorts/yf0y4R83hto

## Ep. 4 — `SIM_BUMPS_V2_S004`

- **Judul YouTube:** Cars VS Giant Speed Bumps! Who Survives? 🚗💥 | Ep. 4 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S01/E004_2026-09-30_bumps/SIM_BUMPS_V2_S004.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S01/E004_2026-09-30_bumps/SIM_BUMPS_V2_S004.json` · audit: `renders/megawheel_arena/S01/E004_2026-09-30_bumps/SIM_BUMPS_V2_S004_audit.md`
- **Season / seri / seed:** S01 / bumps / 4
- **Tema / narator:** sunset-rain-mountains / en-US-MichelleNeural
- **Durasi:** 49.33 s
- **Tokoh dan hasil:** Level 1: Siren (police) → stuck@obs2; Level 2: Hydro (firetruck) → stuck@obs2; Level 3 (juara): Grizzly (monster2) → win
- **Status:** UPLOADED_SCHEDULED 2026-10-01T15:00:00Z (approve 2026-09-30)
- **Antrian:** SCHEDULED 2026-10-01T15:00:00Z
- **YouTube:** https://www.youtube.com/shorts/3CfgGpkOx3Q

## Ep. 5 — `SIM_POTHOLES_V2_S005`

- **Judul YouTube:** Cars VS Giant Potholes! Who Survives? 🚗💥 | Ep. 5 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S01/E005_2026-09-30_potholes/SIM_POTHOLES_V2_S005.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S01/E005_2026-09-30_potholes/SIM_POTHOLES_V2_S005.json` · audit: `renders/megawheel_arena/S01/E005_2026-09-30_potholes/SIM_POTHOLES_V2_S005_audit.md`
- **Season / seri / seed:** S01 / potholes / 5
- **Tema / narator:** noon-rain-beach / en-US-AriaNeural
- **Durasi:** 47.8 s
- **Tokoh dan hasil:** Level 1: Zippy (sports) → flip@obs2+broken; Level 2: Sprinkles (icecream) → stuck@obs0; Level 3 (juara): Grizzly (monster2) → win
- **Status:** UPLOADED_SCHEDULED 2026-10-01T19:00:00Z (approve 2026-09-30)
- **Antrian:** SCHEDULED 2026-10-01T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/xEWas3W61QU

## Ep. 6 — `SIM_BUMPS_V2_S006`

- **Judul YouTube:** Cars VS Giant Speed Bumps! Who Survives? 🚗💥 | Ep. 6 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S01/E006_2026-09-30_bumps/SIM_BUMPS_V2_S006.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S01/E006_2026-09-30_bumps/SIM_BUMPS_V2_S006.json` · audit: `renders/megawheel_arena/S01/E006_2026-09-30_bumps/SIM_BUMPS_V2_S006_audit.md`
- **Season / seri / seed:** S01 / bumps / 6
- **Tema / narator:** sunset-clear-countryside / en-US-JennyNeural
- **Durasi:** 47.27 s
- **Tokoh dan hasil:** Level 1: Siren (police) → flip@obs2+broken; Level 2: Buster (bus) → flip@obs1+broken; Level 3 (juara): Rocky (monster) → win
- **Status:** UPLOADED_SCHEDULED 2026-10-01T23:00:00Z (approve 2026-09-30)
- **Antrian:** SCHEDULED 2026-10-01T23:00:00Z
- **YouTube:** https://www.youtube.com/shorts/nXlV3f6Wux8

## Ep. 7 — `SIM_SPLASH_V2_S007`

- **Judul YouTube:** Cars VS Slippery Splash Zone! Who Survives? 💦🚗 | Ep. 7 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S01/E007_2026-09-30_splash/SIM_SPLASH_V2_S007.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S01/E007_2026-09-30_splash/SIM_SPLASH_V2_S007.json` · audit: `renders/megawheel_arena/S01/E007_2026-09-30_splash/SIM_SPLASH_V2_S007_audit.md`
- **Season / seri / seed:** S01 / splash / 7
- **Tema / narator:** night-clear-desert / en-US-AvaMultilingualNeural
- **Durasi:** 48.4 s
- **Tokoh dan hasil:** Level 1: Tilly (taxi) → pit@obs0; Level 2: Sprinkles (icecream) → stuck@obs1; Level 3 (juara): Titan (bigrig) → win
- **Status:** UPLOADED_SCHEDULED 2026-10-03T15:00:00Z (approve 2026-09-30)
- **Antrian:** SCHEDULED 2026-10-03T15:00:00Z
- **YouTube:** https://www.youtube.com/shorts/0FEC9QmNYw0

## Ep. 8 — `SIM_LAVA_V2_S003`

- **Judul YouTube:** Cars VS Lava Road! Who Survives? 🌋🔥 | Ep. 8 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S01/E008_2026-09-30_lava/SIM_LAVA_V2_S003.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S01/E008_2026-09-30_lava/SIM_LAVA_V2_S003.json` · audit: `renders/megawheel_arena/S01/E008_2026-09-30_lava/SIM_LAVA_V2_S003_audit.md`
- **Season / seri / seed:** S01 / lava / 3
- **Tema / narator:** morning-clear-volcano / en-US-AriaNeural
- **Durasi:** 46.2 s
- **Tokoh dan hasil:** Level 1: Zippy (sports) → pit@obs0; Level 2: Hydro (firetruck) → lava@obs2+broken; Level 3 (juara): Titan (bigrig) → win
- **Status:** UPLOADED_SCHEDULED 2026-10-04T15:00:00Z (approve 2026-09-30)
- **Antrian:** SCHEDULED 2026-10-04T15:00:00Z
- **YouTube:** https://www.youtube.com/shorts/LIP2P98Be6M

## Ep. 9 — `SIM_RACE25D_V1_S001`

- **Judul YouTube:** Slippery Race Showdown! Who Wins? 🏁💦 | Ep. 9 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S01/E009_2026-09-30_race25d/SIM_RACE25D_V1_S001.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S01/E009_2026-09-30_race25d/SIM_RACE25D_V1_S001.json` · audit: `renders/megawheel_arena/S01/E009_2026-09-30_race25d/SIM_RACE25D_V1_S001_audit.md`
- **Season / seri / seed:** S01 / race25d / 1
- **Tema / narator:** noon-clear-city / en-US-EmmaMultilingualNeural
- **Durasi:** 29.23 s
- **Tokoh dan hasil:** Level 1: Nitro (f1) → win+jump+bump; Level 2: Hydro (firetruck) → p3; Level 3 (juara): Siren (police) → p2; Level 4: Tilly (taxi) → p4+spin
- **Status:** UPLOADED_SCHEDULED 2026-10-02T19:00:00Z (approve 2026-09-30)
- **Antrian:** SCHEDULED 2026-10-02T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/lA92He_9FeQ

## Ep. 10 — `SIM_RACE25D_V2_S002`

- **Judul YouTube:** Meteors, Lasers & Lava! Who Wins the Race? 🏁 | Ep. 10 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S01/E010_2026-09-30_race25d/SIM_RACE25D_V2_S002.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S01/E010_2026-09-30_race25d/SIM_RACE25D_V2_S002.json` · audit: `renders/megawheel_arena/S01/E010_2026-09-30_race25d/SIM_RACE25D_V2_S002_audit.md`
- **Season / seri / seed:** S01 / race25d / 2
- **Tema / narator:** morning-clear-desert / en-US-MichelleNeural
- **Durasi:** 32.8 s
- **Tokoh dan hasil:** Level 1: Nitro (f1) → p3+dragon_ice; Level 2: Buster (bus) → win+lava; Level 3 (juara): Zippy (sports) → p2; Level 4: Tilly (taxi) → p4+ufo
- **Status:** UPLOADED_SCHEDULED 2026-10-03T19:00:00Z (approve 2026-10-01)
- **Antrian:** SCHEDULED 2026-10-03T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/0o6TY6tXF_c

## Ep. 11 — `SIM_RACE25D_V2_S003`

- **Judul YouTube:** Wildest Race Ever! Who Crosses First? 🏁 | Ep. 11 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S01/E011_2026-09-30_race25d/SIM_RACE25D_V2_S003.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S01/E011_2026-09-30_race25d/SIM_RACE25D_V2_S003.json` · audit: `renders/megawheel_arena/S01/E011_2026-09-30_race25d/SIM_RACE25D_V2_S003_audit.md`
- **Season / seri / seed:** S01 / race25d / 3
- **Tema / narator:** night-clear-city / en-US-AvaMultilingualNeural
- **Durasi:** 34.97 s
- **Tokoh dan hasil:** Level 1: Sprinkles (icecream) → p2; Level 2: Siren (police) → p4+dragon_fire; Level 3 (juara): Nitro (f1) → p3+meteor; Level 4: Rocky (monster) → win+dodge_lava
- **Status:** UPLOADED_SCHEDULED 2026-10-04T19:00:00Z (approve 2026-10-01)
- **Antrian:** SCHEDULED 2026-10-04T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/WinoMp1Dmzw

## Ep. 12 — `SIM_RACE25D_V2_S004`

- **Judul YouTube:** 4 Cars, 1 Finish Line! Who Wins? 🏁 | Ep. 12 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S01/E012_2026-09-30_race25d/SIM_RACE25D_V2_S004.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S01/E012_2026-09-30_race25d/SIM_RACE25D_V2_S004.json` · audit: `renders/megawheel_arena/S01/E012_2026-09-30_race25d/SIM_RACE25D_V2_S004_audit.md`
- **Season / seri / seed:** S01 / race25d / 4
- **Tema / narator:** noon-snow-mountains / en-US-MichelleNeural
- **Durasi:** 35.1 s
- **Tokoh dan hasil:** Level 1: Titan (bigrig) → p4+dragon_fire; Level 2: Grizzly (monster2) → p3+meteor; Level 3 (juara): Zippy (sports) → win+dodge_pothole; Level 4: Siren (police) → p2
- **Status:** UPLOADED_SCHEDULED 2026-10-05T19:00:00Z (approve 2026-10-01)
- **Antrian:** SCHEDULED 2026-10-05T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/ABojeEOuK4M

## Ep. 13 — `SIM_RACE25D_V2_S005`

- **Judul YouTube:** Crazy Obstacle Race! Who Survives? 🏁💥 | Ep. 13 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S01/E013_2026-09-30_race25d/SIM_RACE25D_V2_S005.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S01/E013_2026-09-30_race25d/SIM_RACE25D_V2_S005.json` · audit: `renders/megawheel_arena/S01/E013_2026-09-30_race25d/SIM_RACE25D_V2_S005_audit.md`
- **Season / seri / seed:** S01 / race25d / 5
- **Tema / narator:** noon-clear-city / en-US-AriaNeural
- **Durasi:** 33.43 s
- **Tokoh dan hasil:** Level 1: Hydro (firetruck) → win; Level 2: Rocky (monster) → p2; Level 3 (juara): Tilly (taxi) → p3+meteor+dodge_wall; Level 4: Nitro (f1) → p4+ufo
- **Status:** UPLOADED_SCHEDULED 2026-10-06T19:00:00Z (approve 2026-10-01)
- **Antrian:** SCHEDULED 2026-10-06T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/qePl8AzQ9Rw

## Ep. 14 — `SIM_RACE25D_V2_S006`

- **Judul YouTube:** Meteors, Lasers & Lava! Who Wins the Race? 🏁 | Ep. 14 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S01/E014_2026-09-30_race25d/SIM_RACE25D_V2_S006.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S01/E014_2026-09-30_race25d/SIM_RACE25D_V2_S006.json` · audit: `renders/megawheel_arena/S01/E014_2026-09-30_race25d/SIM_RACE25D_V2_S006_audit.md`
- **Season / seri / seed:** S01 / race25d / 6
- **Tema / narator:** sunset-clear-mountains / en-US-JennyNeural
- **Durasi:** 35.23 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → p3+crusher; Level 2: Grizzly (monster2) → p4+ufo; Level 3 (juara): Zippy (sports) → p2+meteor; Level 4: Siren (police) → win
- **Status:** UPLOADED_SCHEDULED 2026-10-07T19:00:00Z (approve 2026-10-01)
- **Antrian:** SCHEDULED 2026-10-07T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/_CL0pzpWPTg

## Ep. 15 — `SIM_RACE25D_V2_S007`

- **Judul YouTube:** Wildest Race Ever! Who Crosses First? 🏁 | Ep. 15 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S01/E015_2026-09-30_race25d/SIM_RACE25D_V2_S007.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S01/E015_2026-09-30_race25d/SIM_RACE25D_V2_S007.json` · audit: `renders/megawheel_arena/S01/E015_2026-09-30_race25d/SIM_RACE25D_V2_S007_audit.md`
- **Season / seri / seed:** S01 / race25d / 7
- **Tema / narator:** morning-clear-beach / en-US-EmmaMultilingualNeural
- **Durasi:** 34.17 s
- **Tokoh dan hasil:** Level 1: Hydro (firetruck) → p4+dragon_ice; Level 2: Nitro (f1) → win+dodge_puddle; Level 3 (juara): Rocky (monster) → p3+dragon_fire; Level 4: Tilly (taxi) → p2
- **Status:** UPLOADED_SCHEDULED 2026-10-08T19:00:00Z (approve 2026-10-01)
- **Antrian:** SCHEDULED 2026-10-08T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/grvQnQ1E94k

## Ep. 16 — `SIM_SPLASH_V2_S011`

- **Judul YouTube:** Cars VS Slippery Splash Zone! Who Survives? 💦🚗 | Ep. 16 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S01/E016_2026-10-01_splash/SIM_SPLASH_V2_S011.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S01/E016_2026-10-01_splash/SIM_SPLASH_V2_S011.json` · audit: `renders/megawheel_arena/S01/E016_2026-10-01_splash/SIM_SPLASH_V2_S011_audit.md`
- **Season / seri / seed:** S01 / splash / 11
- **Tema / narator:** morning-clear-countryside / chatterbox:f1
- **Durasi:** 56.5 s
- **Tokoh dan hasil:** Level 1: Nitro (f1) → flip@obs2+broken; Level 2: Buster (bus) → pit@obs0+broken; Level 3 (juara): Hydro (firetruck) → win
- **Status:** UPLOADED_SCHEDULED 2026-10-05T15:00:00Z (approve 2026-10-01)
- **Antrian:** SCHEDULED 2026-10-05T15:00:00Z
- **YouTube:** https://www.youtube.com/shorts/_lZj6d402lU

## Ep. 17 — `SIM_POTHOLES_V2_S007`

- **Judul YouTube:** Cars VS Giant Potholes! Who Survives? 🚗💥 | Ep. 17 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S01/E017_2026-10-01_potholes/SIM_POTHOLES_V2_S007.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S01/E017_2026-10-01_potholes/SIM_POTHOLES_V2_S007.json` · audit: `renders/megawheel_arena/S01/E017_2026-10-01_potholes/SIM_POTHOLES_V2_S007_audit.md`
- **Season / seri / seed:** S01 / potholes / 7
- **Tema / narator:** sunset-clear-mountains / chatterbox:m1
- **Durasi:** 49.33 s
- **Tokoh dan hasil:** Level 1: Zippy (sports) → pit@obs2+broken; Level 2: Sprinkles (icecream) → stuck@obs0; Level 3 (juara): Buster (bus) → win
- **Status:** UPLOADED_SCHEDULED 2026-10-06T15:00:00Z (approve 2026-10-01)
- **Antrian:** SCHEDULED 2026-10-06T15:00:00Z
- **YouTube:** https://www.youtube.com/shorts/15-W4OJNtt4

## Ep. 18 — `SIM_BUMPS_V2_S010`

- **Judul YouTube:** Cars VS Giant Speed Bumps! Who Survives? 🚗💥 | Ep. 18 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S01/E018_2026-10-01_bumps/SIM_BUMPS_V2_S010.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S01/E018_2026-10-01_bumps/SIM_BUMPS_V2_S010.json` · audit: `renders/megawheel_arena/S01/E018_2026-10-01_bumps/SIM_BUMPS_V2_S010_audit.md`
- **Season / seri / seed:** S01 / bumps / 10
- **Tema / narator:** noon-clear-beach / chatterbox:f1
- **Durasi:** 48.57 s
- **Tokoh dan hasil:** Level 1: Tilly (taxi) → flip@obs2+broken; Level 2: Titan (bigrig) → stuck@obs1; Level 3 (juara): Grizzly (monster2) → win
- **Status:** UPLOADED_SCHEDULED 2026-10-07T15:00:00Z (approve 2026-10-01)
- **Antrian:** SCHEDULED 2026-10-07T15:00:00Z
- **YouTube:** https://www.youtube.com/shorts/dO6mPkPhO70

## Ep. 19 — `SIM_LAVA_V2_S021`

- **Judul YouTube:** Cars VS Lava Road! Who Survives? 🌋🔥 | Ep. 19 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S01/E019_2026-10-01_lava/SIM_LAVA_V2_S021.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S01/E019_2026-10-01_lava/SIM_LAVA_V2_S021.json` · audit: `renders/megawheel_arena/S01/E019_2026-10-01_lava/SIM_LAVA_V2_S021_audit.md`
- **Season / seri / seed:** S01 / lava / 21
- **Tema / narator:** night-clear-volcano / chatterbox:m1
- **Durasi:** 46.07 s
- **Tokoh dan hasil:** Level 1: Siren (police) → pit@obs0; Level 2: Buster (bus) → lava@obs1+broken; Level 3 (juara): Hydro (firetruck) → win
- **Status:** UPLOADED_SCHEDULED 2026-10-08T15:00:00Z (approve 2026-10-01)
- **Antrian:** SCHEDULED 2026-10-08T15:00:00Z
- **YouTube:** https://www.youtube.com/shorts/6YB8aBiEn_o

## Ep. 20 — `SIM_SPLASH_V2_S012`

- **Judul YouTube:** Cars VS Slippery Splash Zone! Who Survives? 💦🚗 | Ep. 20 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S01/E020_2026-10-01_splash/SIM_SPLASH_V2_S012.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S01/E020_2026-10-01_splash/SIM_SPLASH_V2_S012.json` · audit: `renders/megawheel_arena/S01/E020_2026-10-01_splash/SIM_SPLASH_V2_S012_audit.md`
- **Season / seri / seed:** S01 / splash / 12
- **Tema / narator:** noon-clear-city / chatterbox:m1
- **Durasi:** 48.9 s
- **Tokoh dan hasil:** Level 1: Nitro (f1) → flip@obs2; Level 2: Sprinkles (icecream) → pit@obs0+broken; Level 3 (juara): Tilly (taxi) → win
- **Status:** UPLOADED_SCHEDULED 2026-10-09T15:00:00Z (approve 2026-10-01)
- **Antrian:** SCHEDULED 2026-10-09T15:00:00Z
- **YouTube:** https://www.youtube.com/shorts/16KM8XY8BCA

## Ep. 21 — `SIM_POTHOLES_V2_S008`

- **Judul YouTube:** Cars VS Giant Potholes! Who Survives? 🚗💥 | Ep. 21 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S01/E021_2026-10-01_potholes/SIM_POTHOLES_V2_S008.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S01/E021_2026-10-01_potholes/SIM_POTHOLES_V2_S008.json` · audit: `renders/megawheel_arena/S01/E021_2026-10-01_potholes/SIM_POTHOLES_V2_S008_audit.md`
- **Season / seri / seed:** S01 / potholes / 8
- **Tema / narator:** morning-clear-desert / chatterbox:f1
- **Durasi:** 46.7 s
- **Tokoh dan hasil:** Level 1: Zippy (sports) → flip@obs2+broken; Level 2: Titan (bigrig) → stuck@obs0; Level 3 (juara): Sprinkles (icecream) → win
- **Status:** UPLOADED_SCHEDULED 2026-10-10T15:00:00Z (approve 2026-10-01)
- **Antrian:** SCHEDULED 2026-10-10T15:00:00Z
- **YouTube:** https://www.youtube.com/shorts/ggvN5p10cfQ

## Ep. 22 — `SIM_SMASH25D_V4_S001`

- **Judul YouTube:** Last Car Standing Wins! 💥 | Ep. 22 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S01/E022_2026-10-01_smash25d/SIM_SMASH25D_V4_S001.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S01/E022_2026-10-01_smash25d/SIM_SMASH25D_V4_S001.json` · audit: `renders/megawheel_arena/S01/E022_2026-10-01_smash25d/SIM_SMASH25D_V4_S001_audit.md`
- **Season / seri / seed:** S01 / smash25d / 1
- **Tema / narator:** night-clear-desert / chatterbox:mw-announcers-m1f1
- **Durasi:** 49.93 s
- **Tokoh dan hasil:** Level 1: Grizzly (monster2) → p4+wreck; Level 2: Titan (bigrig) → p3+ring; Level 3 (juara): Siren (police) → win; Level 4: Nitro (f1) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-10-02T23:00:00Z (approve 2026-10-01)
- **Antrian:** SCHEDULED 2026-10-02T23:00:00Z
- **YouTube:** https://www.youtube.com/shorts/Q-7067tL0A8

## Ep. 23 — `SIM_SMASH25D_V4_S003`

- **Judul YouTube:** Crash Battle! Only One Can Win! 💥 | Ep. 23 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S01/E023_2026-10-01_smash25d/SIM_SMASH25D_V4_S003.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S01/E023_2026-10-01_smash25d/SIM_SMASH25D_V4_S003.json` · audit: `renders/megawheel_arena/S01/E023_2026-10-01_smash25d/SIM_SMASH25D_V4_S003_audit.md`
- **Season / seri / seed:** S01 / smash25d / 3
- **Tema / narator:** sunset-clear-city / chatterbox:mw-announcers-m1f1
- **Durasi:** 47.2 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → win; Level 2: Grizzly (monster2) → p2+wreck; Level 3 (juara): Nitro (f1) → p4+ring; Level 4: Siren (police) → p3+wreck
- **Status:** UPLOADED_SCHEDULED 2026-10-03T23:00:00Z (approve 2026-10-01)
- **Antrian:** SCHEDULED 2026-10-03T23:00:00Z
- **YouTube:** https://www.youtube.com/shorts/ZjUnuZvelKY

## Ep. 24 — `SIM_SMASH25D_V4_S007`

- **Judul YouTube:** Crash Battle! Only One Can Win! 💥 | Ep. 24 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S01/E024_2026-10-01_smash25d/SIM_SMASH25D_V4_S007.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S01/E024_2026-10-01_smash25d/SIM_SMASH25D_V4_S007.json` · audit: `renders/megawheel_arena/S01/E024_2026-10-01_smash25d/SIM_SMASH25D_V4_S007_audit.md`
- **Season / seri / seed:** S01 / smash25d / 7
- **Tema / narator:** morning-clear-mountains / chatterbox:mw-announcers-m1f1
- **Durasi:** 48.1 s
- **Tokoh dan hasil:** Level 1: Titan (bigrig) → p4+ring; Level 2: Rocky (monster) → p2+wreck; Level 3 (juara): Tilly (taxi) → win; Level 4: Siren (police) → p3+ring
- **Status:** UPLOADED_SCHEDULED 2026-10-04T23:00:00Z (approve 2026-10-01)
- **Antrian:** SCHEDULED 2026-10-04T23:00:00Z
- **YouTube:** https://www.youtube.com/shorts/RCBE3lgA2uo

## Ep. 25 — `SIM_SMASH25D_V4_S008`

- **Judul YouTube:** 4 Cars Enter, 1 Survives! 💥 Smash Arena | Ep. 25 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S01/E025_2026-10-01_smash25d/SIM_SMASH25D_V4_S008.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S01/E025_2026-10-01_smash25d/SIM_SMASH25D_V4_S008.json` · audit: `renders/megawheel_arena/S01/E025_2026-10-01_smash25d/SIM_SMASH25D_V4_S008_audit.md`
- **Season / seri / seed:** S01 / smash25d / 8
- **Tema / narator:** night-snow-countryside / chatterbox:mw-announcers-m1f1
- **Durasi:** 45.93 s
- **Tokoh dan hasil:** Level 1: Rocky (monster) → p2+ring; Level 2: Hydro (firetruck) → p4+ring; Level 3 (juara): Zippy (sports) → win; Level 4: Tilly (taxi) → p3+ring
- **Status:** UPLOADED_SCHEDULED 2026-10-05T23:00:00Z (approve 2026-10-01)
- **Antrian:** SCHEDULED 2026-10-05T23:00:00Z
- **YouTube:** https://www.youtube.com/shorts/5ljCNw1Hnlg

## Ep. 26 — `SIM_SMASH25D_V4_S011`

- **Judul YouTube:** Crash Battle! Only One Can Win! 💥 | Ep. 26 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S01/E026_2026-10-01_smash25d/SIM_SMASH25D_V4_S011.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S01/E026_2026-10-01_smash25d/SIM_SMASH25D_V4_S011.json` · audit: `renders/megawheel_arena/S01/E026_2026-10-01_smash25d/SIM_SMASH25D_V4_S011_audit.md`
- **Season / seri / seed:** S01 / smash25d / 11
- **Tema / narator:** sunset-clear-desert / chatterbox:mw-announcers-m1f1
- **Durasi:** 52.87 s
- **Tokoh dan hasil:** Level 1: Rocky (monster) → win; Level 2: Sprinkles (icecream) → p2+ring; Level 3 (juara): Siren (police) → p3+ring; Level 4: Zippy (sports) → p4+ring
- **Status:** UPLOADED_SCHEDULED 2026-10-06T23:00:00Z (approve 2026-10-01)
- **Antrian:** SCHEDULED 2026-10-06T23:00:00Z
- **YouTube:** https://www.youtube.com/shorts/eQQzWYXAda8

## Ep. 27 — `SIM_SMASH25D_V4_S012`

- **Judul YouTube:** 4 Cars Enter, 1 Survives! 💥 Smash Arena | Ep. 27 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S01/E027_2026-10-01_smash25d/SIM_SMASH25D_V4_S012.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S01/E027_2026-10-01_smash25d/SIM_SMASH25D_V4_S012.json` · audit: `renders/megawheel_arena/S01/E027_2026-10-01_smash25d/SIM_SMASH25D_V4_S012_audit.md`
- **Season / seri / seed:** S01 / smash25d / 12
- **Tema / narator:** night-clear-beach / chatterbox:mw-announcers-m1f1
- **Durasi:** 47.0 s
- **Tokoh dan hasil:** Level 1: Titan (bigrig) → win; Level 2: Grizzly (monster2) → p3+ring; Level 3 (juara): Tilly (taxi) → p4+ring; Level 4: Zippy (sports) → p2+ring
- **Status:** UPLOADED_SCHEDULED 2026-10-07T23:00:00Z (approve 2026-10-01)
- **Antrian:** SCHEDULED 2026-10-07T23:00:00Z
- **YouTube:** https://www.youtube.com/shorts/pjx_weAS40w

## Ep. 28 — `SIM_SMASH25D_V4_S014`

- **Judul YouTube:** Who Survives the Smash Arena? 💥 | Ep. 28 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S01/E028_2026-10-01_smash25d/SIM_SMASH25D_V4_S014.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S01/E028_2026-10-01_smash25d/SIM_SMASH25D_V4_S014.json` · audit: `renders/megawheel_arena/S01/E028_2026-10-01_smash25d/SIM_SMASH25D_V4_S014_audit.md`
- **Season / seri / seed:** S01 / smash25d / 14
- **Tema / narator:** noon-rain-countryside / chatterbox:mw-announcers-m1f1
- **Durasi:** 50.03 s
- **Tokoh dan hasil:** Level 1: Hydro (firetruck) → p3+ring; Level 2: Rocky (monster) → p4+wreck; Level 3 (juara): Nitro (f1) → win; Level 4: Tilly (taxi) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-10-08T23:00:00Z (approve 2026-10-01)
- **Antrian:** SCHEDULED 2026-10-08T23:00:00Z
- **YouTube:** https://www.youtube.com/shorts/ZXEi9fG7RZA

## Ep. 29 — `SIM_SMASH25D_V4_S015`

- **Judul YouTube:** Crash Battle! Only One Can Win! 💥 | Ep. 29 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S01/E029_2026-10-01_smash25d/SIM_SMASH25D_V4_S015.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S01/E029_2026-10-01_smash25d/SIM_SMASH25D_V4_S015.json` · audit: `renders/megawheel_arena/S01/E029_2026-10-01_smash25d/SIM_SMASH25D_V4_S015_audit.md`
- **Season / seri / seed:** S01 / smash25d / 15
- **Tema / narator:** noon-clear-beach / chatterbox:mw-announcers-m1f1
- **Durasi:** 49.77 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → p4+ring; Level 2: Grizzly (monster2) → win; Level 3 (juara): Nitro (f1) → p3+ring; Level 4: Zippy (sports) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-10-09T23:00:00Z (approve 2026-10-01)
- **Antrian:** SCHEDULED 2026-10-09T23:00:00Z
- **YouTube:** https://www.youtube.com/shorts/AbvICeQ1lPE

## Ep. 30 — `SIM_POTHOLES_V2_S021`

- **Judul YouTube:** Can Siren the Police Car Survive Giant Potholes? 🚗💥 | Ep. 30 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S01/E030_2026-10-03_potholes/SIM_POTHOLES_V2_S021.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S01/E030_2026-10-03_potholes/SIM_POTHOLES_V2_S021.json` · audit: `renders/megawheel_arena/S01/E030_2026-10-03_potholes/SIM_POTHOLES_V2_S021_audit.md`
- **Season / seri / seed:** S01 / potholes / 21
- **Tema / narator:** night-rain-city / chatterbox:m1
- **Durasi:** 51.07 s
- **Tokoh dan hasil:** Level 1: Siren (police) → rollback@obs2+broken; Level 2: Titan (bigrig) → stuck@obs1; Level 3 (juara): Zippy (sports) → win
- **Status:** UPLOADED_SCHEDULED 2026-10-11T15:00:00Z (approve 2026-10-03)
- **Antrian:** SCHEDULED 2026-10-11T15:00:00Z
- **YouTube:** https://www.youtube.com/shorts/S1t8T9lwAMs

## Ep. 31 — `SIM_RACE25D_V4_S036`

- **Judul YouTube:** Can Zippy Survive the Oil Slick? 🏁 | Ep. 31 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S02/E031_2026-10-04_race25d/SIM_RACE25D_V4_S036.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S02/E031_2026-10-04_race25d/SIM_RACE25D_V4_S036.json` · audit: `renders/megawheel_arena/S02/E031_2026-10-04_race25d/SIM_RACE25D_V4_S036_audit.md`
- **Season / seri / seed:** S02 / race25d / 36
- **Tema / narator:** night-clear-countryside / chatterbox:f1
- **Durasi:** 37.04 s
- **Tokoh dan hasil:** Level 1: Sprinkles (icecream) → p2+dodge_crusher; Level 2: Rocky (monster) → p4+dragon_fire+bump; Level 3 (juara): Tilly (taxi) → win; Level 4: Zippy (sports) → p3+oil
- **Status:** UPLOADED_SCHEDULED 2026-10-09T19:00:00Z (approve 2026-10-04)
- **Antrian:** SCHEDULED 2026-10-09T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/vZFKVw21xA8

## Ep. 32 — `SIM_SMASH25D_V5_S002`

- **Judul YouTube:** Hydro, Grizzly, Siren or Zippy? Last Car Standing! 💥 | Ep. 32 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S02/E032_2026-10-03_smash25d/SIM_SMASH25D_V5_S002.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S02/E032_2026-10-03_smash25d/SIM_SMASH25D_V5_S002.json` · audit: `renders/megawheel_arena/S02/E032_2026-10-03_smash25d/SIM_SMASH25D_V5_S002_audit.md`
- **Season / seri / seed:** S02 / smash25d / 2
- **Tema / narator:** morning-clear-desert / chatterbox:mw-announcers-m1f1
- **Durasi:** 50.08 s
- **Tokoh dan hasil:** Level 1: Hydro (firetruck) → p4+ring; Level 2: Grizzly (monster2) → p2+ring; Level 3 (juara): Siren (police) → win; Level 4: Zippy (sports) → p3+wreck
- **Status:** UPLOADED_SCHEDULED 2026-10-10T23:00:00Z (approve 2026-10-03)
- **Antrian:** SCHEDULED 2026-10-10T23:00:00Z
- **YouTube:** https://www.youtube.com/shorts/k9fMTUKrdeA

## Ep. 33 — `SIM_POTHOLES_V2_S022`

- **Judul YouTube:** Taxi vs Giant Potholes! Can Tilly Make It? 🚗💥 | Ep. 33 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S02/E033_2026-10-03_potholes/SIM_POTHOLES_V2_S022.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S02/E033_2026-10-03_potholes/SIM_POTHOLES_V2_S022.json` · audit: `renders/megawheel_arena/S02/E033_2026-10-03_potholes/SIM_POTHOLES_V2_S022_audit.md`
- **Season / seri / seed:** S02 / potholes / 22
- **Tema / narator:** night-clear-mountains / en-US-EmmaMultilingualNeural
- **Durasi:** 47.97 s
- **Tokoh dan hasil:** Level 1: Tilly (taxi) → rollback@obs2+broken; Level 2: Sprinkles (icecream) → stuck@obs0; Level 3 (juara): Hydro (firetruck) → win
- **Status:** UPLOADED_SCHEDULED 2026-10-12T15:00:00Z (approve 2026-10-03)
- **Antrian:** SCHEDULED 2026-10-12T15:00:00Z
- **YouTube:** https://www.youtube.com/shorts/hBNWKl7lX6I

## Ep. 34 — `SIM_RACE25D_V4_S045`

- **Judul YouTube:** Nitro vs the Giant Hammer! Who Wins the Race? 🏁 | Ep. 34 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S02/E034_2026-10-04_race25d/SIM_RACE25D_V4_S045.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S02/E034_2026-10-04_race25d/SIM_RACE25D_V4_S045.json` · audit: `renders/megawheel_arena/S02/E034_2026-10-04_race25d/SIM_RACE25D_V4_S045_audit.md`
- **Season / seri / seed:** S02 / race25d / 45
- **Tema / narator:** noon-clear-beach / chatterbox:f1
- **Durasi:** 37.11 s
- **Tokoh dan hasil:** Level 1: Hydro (firetruck) → p2+dodge_oil; Level 2: Grizzly (monster2) → win; Level 3 (juara): Nitro (f1) → p3+hammer; Level 4: Zippy (sports) → p4+dragon_ice
- **Status:** UPLOADED_SCHEDULED 2026-10-10T19:00:00Z (approve 2026-10-05)
- **Antrian:** SCHEDULED 2026-10-10T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/nYMwvHZvwmY

## Ep. 35 — `SIM_SMASH25D_V5_S003`

- **Judul YouTube:** Can Tiny Nitro Beat a Big Rig? 💥 | Ep. 35 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S02/E035_2026-10-03_smash25d/SIM_SMASH25D_V5_S003.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S02/E035_2026-10-03_smash25d/SIM_SMASH25D_V5_S003.json` · audit: `renders/megawheel_arena/S02/E035_2026-10-03_smash25d/SIM_SMASH25D_V5_S003_audit.md`
- **Season / seri / seed:** S02 / smash25d / 3
- **Tema / narator:** sunset-clear-city / chatterbox:mw-announcers-m1f1
- **Durasi:** 53.23 s
- **Tokoh dan hasil:** Level 1: Titan (bigrig) → win; Level 2: Grizzly (monster2) → p2+wreck; Level 3 (juara): Nitro (f1) → p4+ring; Level 4: Siren (police) → p3+wreck
- **Status:** UPLOADED_SCHEDULED 2026-10-11T23:00:00Z (approve 2026-10-03)
- **Antrian:** SCHEDULED 2026-10-11T23:00:00Z
- **YouTube:** https://www.youtube.com/shorts/etUL6wxoccA

## Ep. 36 — `SIM_LAVA_POTHOLES_V2_S025`

- **Judul YouTube:** Race Car vs Giant Lava Potholes! Can Nitro Make It? 🌋🔥 | Ep. 36 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S02/E036_2026-10-03_lava_potholes/SIM_LAVA_POTHOLES_V2_S025.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S02/E036_2026-10-03_lava_potholes/SIM_LAVA_POTHOLES_V2_S025.json` · audit: `renders/megawheel_arena/S02/E036_2026-10-03_lava_potholes/SIM_LAVA_POTHOLES_V2_S025_audit.md`
- **Season / seri / seed:** S02 / lava_potholes / 25
- **Tema / narator:** noon-clear-volcano / chatterbox:f1
- **Durasi:** 50.77 s
- **Tokoh dan hasil:** Level 1: Nitro (f1) → pit@obs2+broken; Level 2: Sprinkles (icecream) → stuck@obs0; Level 3 (juara): Tilly (taxi) → win
- **Status:** UPLOADED_SCHEDULED 2026-10-13T15:00:00Z (approve 2026-10-03)
- **Antrian:** SCHEDULED 2026-10-13T15:00:00Z
- **YouTube:** https://www.youtube.com/shorts/8XC7Jkb0aZA

## Ep. 37 — `SIM_RACE25D_V4_S040`

- **Judul YouTube:** Can Tilly Survive the Meteors? 🏁 | Ep. 37 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S02/E037_2026-10-04_race25d/SIM_RACE25D_V4_S040.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S02/E037_2026-10-04_race25d/SIM_RACE25D_V4_S040.json` · audit: `renders/megawheel_arena/S02/E037_2026-10-04_race25d/SIM_RACE25D_V4_S040_audit.md`
- **Season / seri / seed:** S02 / race25d / 40
- **Tema / narator:** noon-clear-countryside / chatterbox:f1
- **Durasi:** 35.25 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → p4+laser; Level 2: Rocky (monster) → p2+dodge_oil; Level 3 (juara): Tilly (taxi) → p3+meteor; Level 4: Zippy (sports) → win
- **Status:** UPLOADED_SCHEDULED 2026-10-11T19:00:00Z (approve 2026-10-04)
- **Antrian:** SCHEDULED 2026-10-11T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/1aa8NVWoMhQ

## Ep. 38 — `SIM_SMASH25D_V5_S004`

- **Judul YouTube:** Fire Truck vs Monster Truck vs Taxi vs Race Car! Who Survives? 💥 | Ep. 38 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S02/E038_2026-10-03_smash25d/SIM_SMASH25D_V5_S004.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S02/E038_2026-10-03_smash25d/SIM_SMASH25D_V5_S004.json` · audit: `renders/megawheel_arena/S02/E038_2026-10-03_smash25d/SIM_SMASH25D_V5_S004_audit.md`
- **Season / seri / seed:** S02 / smash25d / 4
- **Tema / narator:** night-snow-mountains / chatterbox:mw-announcers-m1f1
- **Durasi:** 51.61 s
- **Tokoh dan hasil:** Level 1: Hydro (firetruck) → win; Level 2: Grizzly (monster2) → p4+ring; Level 3 (juara): Tilly (taxi) → p3+wreck; Level 4: Nitro (f1) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-10-12T23:00:00Z (approve 2026-10-03)
- **Antrian:** SCHEDULED 2026-10-12T23:00:00Z
- **YouTube:** https://www.youtube.com/shorts/1g38LQv-7k8

## Ep. 39 — `SIM_POTHOLES_V2_S027`

- **Judul YouTube:** Can Nitro the Race Car Survive Giant Potholes? 🚗💥 | Ep. 39 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S02/E039_2026-10-03_potholes/SIM_POTHOLES_V2_S027.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S02/E039_2026-10-03_potholes/SIM_POTHOLES_V2_S027.json` · audit: `renders/megawheel_arena/S02/E039_2026-10-03_potholes/SIM_POTHOLES_V2_S027_audit.md`
- **Season / seri / seed:** S02 / potholes / 27
- **Tema / narator:** sunset-clear-beach / chatterbox:f1
- **Durasi:** 48.7 s
- **Tokoh dan hasil:** Level 1: Nitro (f1) → pit@obs2+broken; Level 2: Hydro (firetruck) → stuck@obs0; Level 3 (juara): Buster (bus) → win
- **Status:** UPLOADED_SCHEDULED 2026-10-14T15:00:00Z (approve 2026-10-03)
- **Antrian:** SCHEDULED 2026-10-14T15:00:00Z
- **YouTube:** https://www.youtube.com/shorts/_ep2xhmCcMg

## Ep. 40 — `SIM_RACE25D_V4_S037`

- **Judul YouTube:** Can Siren Survive the Oil Slick? 🏁 | Ep. 40 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S02/E040_2026-10-04_race25d/SIM_RACE25D_V4_S037.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S02/E040_2026-10-04_race25d/SIM_RACE25D_V4_S037.json` · audit: `renders/megawheel_arena/S02/E040_2026-10-04_race25d/SIM_RACE25D_V4_S037_audit.md`
- **Season / seri / seed:** S02 / race25d / 37
- **Tema / narator:** morning-snow-city / chatterbox:f1
- **Durasi:** 35.79 s
- **Tokoh dan hasil:** Level 1: Hydro (firetruck) → p4+dragon_fire; Level 2: Grizzly (monster2) → p2+dodge_lava; Level 3 (juara): Tilly (taxi) → win; Level 4: Siren (police) → p3+oil
- **Status:** UPLOADED_SCHEDULED 2026-10-12T19:00:00Z (approve 2026-10-04)
- **Antrian:** SCHEDULED 2026-10-12T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/Gp7yvNydnKs

## Ep. 41 — `SIM_SMASH25D_V5_S005`

- **Judul YouTube:** Sprinkles, Rocky, Zippy or Siren? Last Car Standing! 💥 | Ep. 41 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S02/E041_2026-10-03_smash25d/SIM_SMASH25D_V5_S005.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S02/E041_2026-10-03_smash25d/SIM_SMASH25D_V5_S005.json` · audit: `renders/megawheel_arena/S02/E041_2026-10-03_smash25d/SIM_SMASH25D_V5_S005_audit.md`
- **Season / seri / seed:** S02 / smash25d / 5
- **Tema / narator:** noon-clear-city / chatterbox:mw-announcers-m1f1
- **Durasi:** 50.47 s
- **Tokoh dan hasil:** Level 1: Sprinkles (icecream) → p2+ring; Level 2: Rocky (monster) → win; Level 3 (juara): Zippy (sports) → p3+wreck; Level 4: Siren (police) → p4+ring
- **Status:** UPLOADED_SCHEDULED 2026-10-13T23:00:00Z (approve 2026-10-03)
- **Antrian:** SCHEDULED 2026-10-13T23:00:00Z
- **YouTube:** https://www.youtube.com/shorts/2ekvyKZl7v8

## Ep. 42 — `SIM_LAVA_POTHOLES_V2_S026`

- **Judul YouTube:** Will Siren the Police Car Survive Giant Lava Potholes? 🌋🔥 | Ep. 42 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S02/E042_2026-10-03_lava_potholes/SIM_LAVA_POTHOLES_V2_S026.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S02/E042_2026-10-03_lava_potholes/SIM_LAVA_POTHOLES_V2_S026.json` · audit: `renders/megawheel_arena/S02/E042_2026-10-03_lava_potholes/SIM_LAVA_POTHOLES_V2_S026_audit.md`
- **Season / seri / seed:** S02 / lava_potholes / 26
- **Tema / narator:** morning-clear-volcano / chatterbox:m1
- **Durasi:** 46.77 s
- **Tokoh dan hasil:** Level 1: Siren (police) → rollback@obs2+broken; Level 2: Titan (bigrig) → stuck@obs0; Level 3 (juara): Nitro (f1) → win
- **Status:** UPLOADED_SCHEDULED 2026-10-15T15:00:00Z (approve 2026-10-03)
- **Antrian:** SCHEDULED 2026-10-15T15:00:00Z
- **YouTube:** https://www.youtube.com/shorts/ivasm__dTxM

## Ep. 43 — `SIM_RACE25D_V4_S044`

- **Judul YouTube:** Can Nitro Survive the Giant Hammer? 🏁 | Ep. 43 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S02/E043_2026-10-04_race25d/SIM_RACE25D_V4_S044.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S02/E043_2026-10-04_race25d/SIM_RACE25D_V4_S044.json` · audit: `renders/megawheel_arena/S02/E043_2026-10-04_race25d/SIM_RACE25D_V4_S044_audit.md`
- **Season / seri / seed:** S02 / race25d / 44
- **Tema / narator:** sunset-clear-mountains / chatterbox:m1
- **Durasi:** 34.56 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → p4+oil; Level 2: Grizzly (monster2) → p2; Level 3 (juara): Nitro (f1) → p3+hammer; Level 4: Zippy (sports) → win+dodge_lava
- **Status:** UPLOADED_SCHEDULED 2026-10-13T19:00:00Z (approve 2026-10-05)
- **Antrian:** SCHEDULED 2026-10-13T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/MsJCeAgnOrY

## Ep. 44 — `SIM_SMASH25D_V5_S008`

- **Judul YouTube:** Titan, Rocky, Tilly or Zippy? Last Car Standing! 💥 | Ep. 44 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S02/E044_2026-10-03_smash25d/SIM_SMASH25D_V5_S008.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S02/E044_2026-10-03_smash25d/SIM_SMASH25D_V5_S008.json` · audit: `renders/megawheel_arena/S02/E044_2026-10-03_smash25d/SIM_SMASH25D_V5_S008_audit.md`
- **Season / seri / seed:** S02 / smash25d / 8
- **Tema / narator:** morning-snow-countryside / chatterbox:mw-announcers-m1f1
- **Durasi:** 50.17 s
- **Tokoh dan hasil:** Level 1: Titan (bigrig) → p3+ring; Level 2: Rocky (monster) → p2+ring; Level 3 (juara): Tilly (taxi) → win; Level 4: Zippy (sports) → p4+ring
- **Status:** UPLOADED_SCHEDULED 2026-10-14T23:00:00Z (approve 2026-10-03)
- **Antrian:** SCHEDULED 2026-10-14T23:00:00Z
- **YouTube:** https://www.youtube.com/shorts/qNLPmagWH3M

## Ep. 45 — `SIM_BUMPS_V2_S021`

- **Judul YouTube:** Can Zippy the Sports Car Survive Giant Speed Bumps? 🚗💥 | Ep. 45 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S02/E045_2026-10-03_bumps/SIM_BUMPS_V2_S021.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S02/E045_2026-10-03_bumps/SIM_BUMPS_V2_S021.json` · audit: `renders/megawheel_arena/S02/E045_2026-10-03_bumps/SIM_BUMPS_V2_S021_audit.md`
- **Season / seri / seed:** S02 / bumps / 21
- **Tema / narator:** sunset-rain-beach / chatterbox:m1
- **Durasi:** 49.33 s
- **Tokoh dan hasil:** Level 1: Zippy (sports) → flip@obs2; Level 2: Buster (bus) → flip@obs1+broken; Level 3 (juara): Rocky (monster) → win
- **Status:** UPLOADED_SCHEDULED 2026-10-16T15:00:00Z (approve 2026-10-03)
- **Antrian:** SCHEDULED 2026-10-16T15:00:00Z
- **YouTube:** https://www.youtube.com/shorts/Sh2WfMcLj-M

## Ep. 46 — `SIM_RACE25D_V4_S046`

- **Judul YouTube:** Can Nitro Survive the Meteors? 🏁 | Ep. 46 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S02/E046_2026-10-04_race25d/SIM_RACE25D_V4_S046.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S02/E046_2026-10-04_race25d/SIM_RACE25D_V4_S046.json` · audit: `renders/megawheel_arena/S02/E046_2026-10-04_race25d/SIM_RACE25D_V4_S046_audit.md`
- **Season / seri / seed:** S02 / race25d / 46
- **Tema / narator:** morning-clear-desert / chatterbox:m1
- **Durasi:** 35.67 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → p3; Level 2: Grizzly (monster2) → p2+dodge_oil; Level 3 (juara): Nitro (f1) → win+meteor; Level 4: Siren (police) → p4+wall
- **Status:** UPLOADED_SCHEDULED 2026-10-14T19:00:00Z (approve 2026-10-05)
- **Antrian:** SCHEDULED 2026-10-14T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/BJhlWYkiHF8

## Ep. 47 — `SIM_SMASH25D_V5_S009`

- **Judul YouTube:** Can Tiny Tilly Beat a School Bus? 💥 | Ep. 47 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S02/E047_2026-10-03_smash25d/SIM_SMASH25D_V5_S009.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S02/E047_2026-10-03_smash25d/SIM_SMASH25D_V5_S009.json` · audit: `renders/megawheel_arena/S02/E047_2026-10-03_smash25d/SIM_SMASH25D_V5_S009_audit.md`
- **Season / seri / seed:** S02 / smash25d / 9
- **Tema / narator:** night-clear-desert / chatterbox:mw-announcers-m1f1
- **Durasi:** 48.4 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → p3+ring; Level 2: Grizzly (monster2) → win; Level 3 (juara): Tilly (taxi) → p4+ring; Level 4: Siren (police) → p2+ring
- **Status:** UPLOADED_SCHEDULED 2026-10-15T23:00:00Z (approve 2026-10-03)
- **Antrian:** SCHEDULED 2026-10-15T23:00:00Z
- **YouTube:** https://www.youtube.com/shorts/eWqvYeCTWqk

## Ep. 48 — `SIM_POTHOLES_V2_S031`

- **Judul YouTube:** Police Car vs Giant Potholes! Can Siren Make It? 🚗💥 | Ep. 48 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S02/E048_2026-10-04_potholes/SIM_POTHOLES_V2_S031.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S02/E048_2026-10-04_potholes/SIM_POTHOLES_V2_S031.json` · audit: `renders/megawheel_arena/S02/E048_2026-10-04_potholes/SIM_POTHOLES_V2_S031_audit.md`
- **Season / seri / seed:** S02 / potholes / 31
- **Tema / narator:** morning-clear-desert / chatterbox:m1
- **Durasi:** 50.03 s
- **Tokoh dan hasil:** Level 1: Siren (police) → stuck@obs1+broken; Level 2: Hydro (firetruck) → pit@obs0+broken; Level 3 (juara): Zippy (sports) → win
- **Status:** UPLOADED_SCHEDULED 2026-10-17T15:00:00Z (approve 2026-10-04)
- **Antrian:** SCHEDULED 2026-10-17T15:00:00Z
- **YouTube:** https://www.youtube.com/shorts/c8Y6AecAUCI

## Ep. 49 — `SIM_RACE25D_V4_S043`

- **Judul YouTube:** Can Siren Survive the Giant Hammer? 🏁 | Ep. 49 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S02/E049_2026-10-04_race25d/SIM_RACE25D_V4_S043.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S02/E049_2026-10-04_race25d/SIM_RACE25D_V4_S043.json` · audit: `renders/megawheel_arena/S02/E049_2026-10-04_race25d/SIM_RACE25D_V4_S043_audit.md`
- **Season / seri / seed:** S02 / race25d / 43
- **Tema / narator:** night-rain-city / chatterbox:f1
- **Durasi:** 39.04 s
- **Tokoh dan hasil:** Level 1: Titan (bigrig) → p3+dodge_crusher; Level 2: Rocky (monster) → p2; Level 3 (juara): Tilly (taxi) → win+ramp; Level 4: Siren (police) → p4+hammer
- **Status:** UPLOADED_SCHEDULED 2026-10-15T19:00:00Z (approve 2026-10-04)
- **Antrian:** SCHEDULED 2026-10-15T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/6HkCyVZqXrc

## Ep. 50 — `SIM_POTHOLES_V2_S028`

- **Judul YouTube:** Race Car vs Giant Potholes! Can Nitro Make It? 🚗💥 | Ep. 50 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S02/E050_2026-10-04_potholes/SIM_POTHOLES_V2_S028.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S02/E050_2026-10-04_potholes/SIM_POTHOLES_V2_S028.json` · audit: `renders/megawheel_arena/S02/E050_2026-10-04_potholes/SIM_POTHOLES_V2_S028_audit.md`
- **Season / seri / seed:** S02 / potholes / 28
- **Tema / narator:** morning-clear-countryside / chatterbox:m1
- **Durasi:** 47.17 s
- **Tokoh dan hasil:** Level 1: Nitro (f1) → pit@obs0+broken; Level 2: Hydro (firetruck) → stuck@obs0; Level 3 (juara): Sprinkles (icecream) → win
- **Status:** UPLOADED_SCHEDULED 2026-10-18T15:00:00Z (approve 2026-10-04)
- **Antrian:** SCHEDULED 2026-10-18T15:00:00Z
- **YouTube:** https://www.youtube.com/shorts/8_uVESE2cr4

## Ep. 51 — `SIM_POTHOLES_V2_S029`

- **Judul YouTube:** Will Siren the Police Car Survive Giant Potholes? 🚗💥 | Ep. 51 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S02/E051_2026-10-04_potholes/SIM_POTHOLES_V2_S029.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S02/E051_2026-10-04_potholes/SIM_POTHOLES_V2_S029.json` · audit: `renders/megawheel_arena/S02/E051_2026-10-04_potholes/SIM_POTHOLES_V2_S029_audit.md`
- **Season / seri / seed:** S02 / potholes / 29
- **Tema / narator:** sunset-clear-beach / chatterbox:f1
- **Durasi:** 50.0 s
- **Tokoh dan hasil:** Level 1: Siren (police) → flip@obs0; Level 2: Titan (bigrig) → stuck@obs0; Level 3 (juara): Nitro (f1) → win
- **Status:** UPLOADED_SCHEDULED 2026-10-19T15:00:00Z (approve 2026-10-04)
- **Antrian:** SCHEDULED 2026-10-19T15:00:00Z
- **YouTube:** https://www.youtube.com/shorts/JYouVAHqUeA

## Ep. 52 — `SIM_DUNGEON_V2_S015`

- **Judul YouTube:** Can Tilly the Taxi Survive Deadly Dungeon Traps? 🪓🌋 NEW 3D Graphics | Ep. 52 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S02/E052_2026-10-07_dungeon/SIM_DUNGEON_V2_S015.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S02/E052_2026-10-07_dungeon/SIM_DUNGEON_V2_S015.json` · audit: `renders/megawheel_arena/S02/E052_2026-10-07_dungeon/SIM_DUNGEON_V2_S015_audit.md`
- **Season / seri / seed:** S02 / dungeon / 15
- **Tema / narator:** noon-clear-volcano / chatterbox:m1
- **Durasi:** 49.3 s
- **Tokoh dan hasil:** Level 1: Tilly (taxi) → smash@obs1+broken; Level 2: Titan (bigrig) → chop@obs0+broken; Level 3 (juara): Siren (police) → win
- **Status:** UPLOADED_SCHEDULED 2026-10-20T15:00:00Z (approve 2026-10-07)
- **Antrian:** SCHEDULED 2026-10-20T15:00:00Z
- **YouTube:** https://www.youtube.com/shorts/DERf3rVbKd0

## Ep. 53 — `SIM_RACE25D_V4_S048`

- **Judul YouTube:** Can Hydro Survive the Giant Hammer? 🏁 | Ep. 53 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S02/E053_2026-10-10_race25d/SIM_RACE25D_V4_S048.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S02/E053_2026-10-10_race25d/SIM_RACE25D_V4_S048.json` · audit: `renders/megawheel_arena/S02/E053_2026-10-10_race25d/SIM_RACE25D_V4_S048_audit.md`
- **Season / seri / seed:** S02 / race25d / 48
- **Tema / narator:** sunset-clear-desert / chatterbox:m1
- **Durasi:** 36.65 s
- **Tokoh dan hasil:** Level 1: Hydro (firetruck) → p3+hammer; Level 2: Grizzly (monster2) → p2; Level 3 (juara): Siren (police) → win+dodge_oil; Level 4: Zippy (sports) → p4+ufo
- **Status:** UPLOADED_SCHEDULED 2026-10-16T19:00:00Z (approve 2026-10-10)
- **Antrian:** SCHEDULED 2026-10-16T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/jbr_oreCvfY

## Ep. 54 — `SIM_RACE25D_V4_S051`

- **Judul YouTube:** Can Siren Survive Falling Containers? 🏁 | Ep. 54 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S02/E054_2026-10-10_race25d/SIM_RACE25D_V4_S051.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S02/E054_2026-10-10_race25d/SIM_RACE25D_V4_S051.json` · audit: `renders/megawheel_arena/S02/E054_2026-10-10_race25d/SIM_RACE25D_V4_S051_audit.md`
- **Season / seri / seed:** S02 / race25d / 51
- **Tema / narator:** morning-clear-mountains / chatterbox:f1
- **Durasi:** 38.48 s
- **Tokoh dan hasil:** Level 1: Hydro (firetruck) → p3; Level 2: Rocky (monster) → p2+dodge_crusher; Level 3 (juara): Siren (police) → p4+container; Level 4: Tilly (taxi) → win+ramp
- **Status:** UPLOADED_SCHEDULED 2026-10-17T19:00:00Z (approve 2026-10-10)
- **Antrian:** SCHEDULED 2026-10-17T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/puxQcUZoOdc

## Ep. 55 — `SIM_RACE25D_V4_S055`

- **Judul YouTube:** Siren vs Falling Containers! Who Wins the Race? 🏁 | Ep. 55 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S02/E055_2026-10-10_race25d/SIM_RACE25D_V4_S055.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S02/E055_2026-10-10_race25d/SIM_RACE25D_V4_S055.json` · audit: `renders/megawheel_arena/S02/E055_2026-10-10_race25d/SIM_RACE25D_V4_S055_audit.md`
- **Season / seri / seed:** S02 / race25d / 55
- **Tema / narator:** noon-rain-beach / chatterbox:m1
- **Durasi:** 35.28 s
- **Tokoh dan hasil:** Level 1: Sprinkles (icecream) → p3+pothole; Level 2: Grizzly (monster2) → p2+ramp; Level 3 (juara): Zippy (sports) → win; Level 4: Siren (police) → p4+container
- **Status:** UPLOADED_SCHEDULED 2026-10-18T19:00:00Z (approve 2026-10-10)
- **Antrian:** SCHEDULED 2026-10-18T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/NaQ5MVI0etc

## Ep. 56 — `SIM_RACE25D_V4_S056`

- **Judul YouTube:** Zippy vs the Oil Slick! Who Wins the Race? 🏁 | Ep. 56 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S02/E056_2026-10-10_race25d/SIM_RACE25D_V4_S056.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S02/E056_2026-10-10_race25d/SIM_RACE25D_V4_S056.json` · audit: `renders/megawheel_arena/S02/E056_2026-10-10_race25d/SIM_RACE25D_V4_S056_audit.md`
- **Season / seri / seed:** S02 / race25d / 56
- **Tema / narator:** morning-snow-city / chatterbox:f1
- **Durasi:** 36.25 s
- **Tokoh dan hasil:** Level 1: Hydro (firetruck) → p2; Level 2: Grizzly (monster2) → win+dodge_lava; Level 3 (juara): Tilly (taxi) → p4+ufo; Level 4: Zippy (sports) → p3+oil
- **Status:** UPLOADED_SCHEDULED 2026-10-19T19:00:00Z (approve 2026-10-10)
- **Antrian:** SCHEDULED 2026-10-19T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/Wls3wOxIct0

## Ep. 57 — `SIM_SMASH25D_V5_S016`

- **Judul YouTube:** Big Rig vs Monster Truck vs Race Car vs Taxi! Who Survives? 💥 | Ep. 57 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S02/E057_2026-10-10_smash25d/SIM_SMASH25D_V5_S016.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S02/E057_2026-10-10_smash25d/SIM_SMASH25D_V5_S016.json` · audit: `renders/megawheel_arena/S02/E057_2026-10-10_smash25d/SIM_SMASH25D_V5_S016_audit.md`
- **Season / seri / seed:** S02 / smash25d / 16
- **Tema / narator:** night-clear-mountains / chatterbox:mw-announcers-m1f1
- **Durasi:** 49.3 s
- **Tokoh dan hasil:** Level 1: Titan (bigrig) → p3+wreck; Level 2: Grizzly (monster2) → win; Level 3 (juara): Nitro (f1) → p4+ring; Level 4: Tilly (taxi) → p2+ring
- **Status:** UPLOADED_SCHEDULED 2026-10-16T23:00:00Z (approve 2026-10-10)
- **Antrian:** SCHEDULED 2026-10-16T23:00:00Z
- **YouTube:** https://www.youtube.com/shorts/6eLjmpy02NM

## Ep. 58 — `SIM_SMASH25D_V5_S017`

- **Judul YouTube:** Sprinkles, Rocky, Nitro or Zippy? Last Car Standing! 💥 | Ep. 58 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S02/E058_2026-10-10_smash25d/SIM_SMASH25D_V5_S017.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S02/E058_2026-10-10_smash25d/SIM_SMASH25D_V5_S017.json` · audit: `renders/megawheel_arena/S02/E058_2026-10-10_smash25d/SIM_SMASH25D_V5_S017_audit.md`
- **Season / seri / seed:** S02 / smash25d / 17
- **Tema / narator:** night-snow-countryside / chatterbox:mw-announcers-m1f1
- **Durasi:** 51.62 s
- **Tokoh dan hasil:** Level 1: Sprinkles (icecream) → p4+ring; Level 2: Rocky (monster) → win; Level 3 (juara): Nitro (f1) → p2+wreck; Level 4: Zippy (sports) → p3+ring
- **Status:** UPLOADED_SCHEDULED 2026-10-17T23:00:00Z (approve 2026-10-10)
- **Antrian:** SCHEDULED 2026-10-17T23:00:00Z
- **YouTube:** https://www.youtube.com/shorts/0UhR4k8z9mk

## Ep. 59 — `SIM_SMASH25D_V5_S018`

- **Judul YouTube:** Can Tiny Nitro Beat a Big Rig? 💥 | Ep. 59 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S02/E059_2026-10-10_smash25d/SIM_SMASH25D_V5_S018.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S02/E059_2026-10-10_smash25d/SIM_SMASH25D_V5_S018.json` · audit: `renders/megawheel_arena/S02/E059_2026-10-10_smash25d/SIM_SMASH25D_V5_S018_audit.md`
- **Season / seri / seed:** S02 / smash25d / 18
- **Tema / narator:** sunset-clear-desert / chatterbox:mw-announcers-m1f1
- **Durasi:** 52.2 s
- **Tokoh dan hasil:** Level 1: Titan (bigrig) → p4+ring; Level 2: Rocky (monster) → win; Level 3 (juara): Tilly (taxi) → p2+ring; Level 4: Nitro (f1) → p3+wreck
- **Status:** UPLOADED_SCHEDULED 2026-10-18T23:00:00Z (approve 2026-10-10)
- **Antrian:** SCHEDULED 2026-10-18T23:00:00Z
- **YouTube:** https://www.youtube.com/shorts/2mJ7FCqvYTg

## Ep. 60 — `SIM_RACE25D_V4_S047`

- **Judul YouTube:** Can Zippy Survive Falling Containers? 🏁 | Ep. 60 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S02/E060_2026-10-08_race25d/SIM_RACE25D_V4_S047.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S02/E060_2026-10-08_race25d/SIM_RACE25D_V4_S047.json` · audit: `renders/megawheel_arena/S02/E060_2026-10-08_race25d/SIM_RACE25D_V4_S047_audit.md`
- **Season / seri / seed:** S02 / race25d / 47
- **Tema / narator:** noon-clear-mountains / chatterbox:f1
- **Durasi:** 38.55 s
- **Tokoh dan hasil:** Level 1: Titan (bigrig) → p3+meteor; Level 2: Grizzly (monster2) → p2+dodge_puddle; Level 3 (juara): Zippy (sports) → p4+container; Level 4: Tilly (taxi) → win
- **Status:** UPLOADED_SCHEDULED 2026-10-20T19:00:00Z (approve 2026-10-10)
- **Antrian:** SCHEDULED 2026-10-20T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/YsTdVDb4fWc

## Ep. 61 — `SIM_RACE25D_V4_S057`

- **Judul YouTube:** Siren vs the Giant Hammer! Who Wins the Race? 🏁 | Ep. 61 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S03/E061_2026-10-10_race25d/SIM_RACE25D_V4_S057.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S03/E061_2026-10-10_race25d/SIM_RACE25D_V4_S057.json` · audit: `renders/megawheel_arena/S03/E061_2026-10-10_race25d/SIM_RACE25D_V4_S057_audit.md`
- **Season / seri / seed:** S03 / race25d / 57
- **Tema / narator:** sunset-rain-beach / chatterbox:m1
- **Durasi:** 35.79 s
- **Tokoh dan hasil:** Level 1: Titan (bigrig) → p3+pothole; Level 2: Rocky (monster) → p2+dodge_wall; Level 3 (juara): Nitro (f1) → win; Level 4: Siren (police) → p4+hammer
- **Status:** UPLOADED_SCHEDULED 2026-10-21T19:00:00Z (approve 2026-10-10)
- **Antrian:** SCHEDULED 2026-10-21T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/qs4m4wnQx2s

## Ep. 62 — `SIM_SMASH25D_V5_S020`

- **Judul YouTube:** Sprinkles, Grizzly, Nitro or Zippy? Last Car Standing! 💥 | Ep. 62 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S03/E062_2026-10-10_smash25d/SIM_SMASH25D_V5_S020.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S03/E062_2026-10-10_smash25d/SIM_SMASH25D_V5_S020.json` · audit: `renders/megawheel_arena/S03/E062_2026-10-10_smash25d/SIM_SMASH25D_V5_S020_audit.md`
- **Season / seri / seed:** S03 / smash25d / 20
- **Tema / narator:** night-clear-mountains / chatterbox:mw-announcers-m1f1
- **Durasi:** 52.13 s
- **Tokoh dan hasil:** Level 1: Sprinkles (icecream) → p2+ring; Level 2: Grizzly (monster2) → win; Level 3 (juara): Nitro (f1) → p3+ring; Level 4: Zippy (sports) → p4+wreck
- **Status:** UPLOADED_SCHEDULED 2026-10-19T23:00:00Z (approve 2026-10-10)
- **Antrian:** SCHEDULED 2026-10-19T23:00:00Z
- **YouTube:** https://www.youtube.com/shorts/lym-XWogLPk

## Ep. 63 — `SIM_SMASH25D_V5_S021`

- **Judul YouTube:** Can Tiny Nitro Beat a School Bus? 💥 | Ep. 63 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S03/E063_2026-10-10_smash25d/SIM_SMASH25D_V5_S021.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S03/E063_2026-10-10_smash25d/SIM_SMASH25D_V5_S021.json` · audit: `renders/megawheel_arena/S03/E063_2026-10-10_smash25d/SIM_SMASH25D_V5_S021_audit.md`
- **Season / seri / seed:** S03 / smash25d / 21
- **Tema / narator:** sunset-rain-city / chatterbox:mw-announcers-m1f1
- **Durasi:** 50.67 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → p4+ring; Level 2: Rocky (monster) → win; Level 3 (juara): Nitro (f1) → p3+ring; Level 4: Siren (police) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-10-20T23:00:00Z (approve 2026-10-10)
- **Antrian:** SCHEDULED 2026-10-20T23:00:00Z
- **YouTube:** https://www.youtube.com/shorts/vZAkrIzQ7zQ

## Ep. 64 — `SIM_PENDULUM_V2_S002`

- **Judul YouTube:** Will Tilly the Taxi Survive A Giant Swinging Wrecking Ball? 💥 | Ep. 64 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S03/E064_2026-10-11_pendulum/SIM_PENDULUM_V2_S002.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S03/E064_2026-10-11_pendulum/SIM_PENDULUM_V2_S002.json` · audit: `renders/megawheel_arena/S03/E064_2026-10-11_pendulum/SIM_PENDULUM_V2_S002_audit.md`
- **Season / seri / seed:** S03 / pendulum / 2
- **Tema / narator:** noon-clear-volcano / chatterbox:m1
- **Durasi:** 57.57 s
- **Tokoh dan hasil:** Level 1: Tilly (taxi) → smash@obs2+broken; Level 2: Buster (bus) → smash@obs2+broken; Level 3 (juara): Titan (bigrig) → win
- **Status:** UPLOADED_SCHEDULED 2026-10-21T15:00:00Z (approve 2026-10-11)
- **Antrian:** SCHEDULED 2026-10-21T15:00:00Z
- **YouTube:** https://www.youtube.com/shorts/YTTl_1sokjE

## Ep. 65 — `SIM_DOMINO_V2_S001`

- **Judul YouTube:** Taxi vs A Wave Of Giant Falling Dominoes! Can Tilly Make It? 🁢 | Ep. 65 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S03/E065_2026-10-11_domino/SIM_DOMINO_V2_S001.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S03/E065_2026-10-11_domino/SIM_DOMINO_V2_S001.json` · audit: `renders/megawheel_arena/S03/E065_2026-10-11_domino/SIM_DOMINO_V2_S001_audit.md`
- **Season / seri / seed:** S03 / domino / 1
- **Tema / narator:** sunset-clear-beach / chatterbox:m1
- **Durasi:** 52.93 s
- **Tokoh dan hasil:** Level 1: Tilly (taxi) → chop@obs1+broken; Level 2: Buster (bus) → chop@obs0+broken; Level 3 (juara): Siren (police) → win
- **Status:** UPLOADED_SCHEDULED 2026-10-22T15:00:00Z (approve 2026-10-11)
- **Antrian:** SCHEDULED 2026-10-22T15:00:00Z
- **YouTube:** https://www.youtube.com/shorts/mVQhUTvk9ZI

## Ep. 66 — `SIM_PINBALL_V2_S004`

- **Judul YouTube:** Race Car vs Giant Pinball Bumpers Over A Lava Pit! Can Nitro Make It? 🔴 | Ep. 66 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S03/E066_2026-10-11_pinball/SIM_PINBALL_V2_S004.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S03/E066_2026-10-11_pinball/SIM_PINBALL_V2_S004.json` · audit: `renders/megawheel_arena/S03/E066_2026-10-11_pinball/SIM_PINBALL_V2_S004_audit.md`
- **Season / seri / seed:** S03 / pinball / 4
- **Tema / narator:** noon-clear-volcano / chatterbox:f1
- **Durasi:** 59.87 s
- **Tokoh dan hasil:** Level 1: Nitro (f1) → pit@obs1+broken; Level 2: Hydro (firetruck) → rollback@obs0+broken; Level 3 (juara): Sprinkles (icecream) → win
- **Status:** UPLOADED_SCHEDULED 2026-10-23T15:00:00Z (approve 2026-10-11)
- **Antrian:** SCHEDULED 2026-10-23T15:00:00Z
- **YouTube:** https://www.youtube.com/shorts/qoeUhMg2-7Q

## Ep. 67 — `SIM_RACE25D_V4_S058`

- **Judul YouTube:** Can Tilly Survive Falling Containers? 🏁 | Ep. 67 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S03/E067_2026-10-11_race25d/SIM_RACE25D_V4_S058.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S03/E067_2026-10-11_race25d/SIM_RACE25D_V4_S058.json` · audit: `renders/megawheel_arena/S03/E067_2026-10-11_race25d/SIM_RACE25D_V4_S058_audit.md`
- **Season / seri / seed:** S03 / race25d / 58
- **Tema / narator:** noon-rain-countryside / chatterbox:f1
- **Durasi:** 35.44 s
- **Tokoh dan hasil:** Level 1: Hydro (firetruck) → p3; Level 2: Grizzly (monster2) → p2; Level 3 (juara): Tilly (taxi) → p4+container; Level 4: Nitro (f1) → win+laser+dodge_puddle
- **Status:** UPLOADED_SCHEDULED 2026-10-22T19:00:00Z (approve 2026-10-11)
- **Antrian:** SCHEDULED 2026-10-22T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/Guo_ikHKcMk

## Ep. 68 — `SIM_RACE25D_V4_S059`

- **Judul YouTube:** Can Grizzly Survive the Giant Hammer? 🏁 | Ep. 68 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S03/E068_2026-10-11_race25d/SIM_RACE25D_V4_S059.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S03/E068_2026-10-11_race25d/SIM_RACE25D_V4_S059.json` · audit: `renders/megawheel_arena/S03/E068_2026-10-11_race25d/SIM_RACE25D_V4_S059_audit.md`
- **Season / seri / seed:** S03 / race25d / 59
- **Tema / narator:** night-clear-desert / chatterbox:f1
- **Durasi:** 37.55 s
- **Tokoh dan hasil:** Level 1: Sprinkles (icecream) → p2+puddle; Level 2: Grizzly (monster2) → p4+hammer; Level 3 (juara): Nitro (f1) → p3+crusher; Level 4: Zippy (sports) → win
- **Status:** UPLOADED_SCHEDULED 2026-10-23T19:00:00Z (approve 2026-10-11)
- **Antrian:** SCHEDULED 2026-10-23T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/_BkZRCpEhPg

## Ep. 69 — `SIM_RACE25D_V4_S060`

- **Judul YouTube:** Can Grizzly Survive Falling Containers? 🏁 | Ep. 69 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S03/E069_2026-10-11_race25d/SIM_RACE25D_V4_S060.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S03/E069_2026-10-11_race25d/SIM_RACE25D_V4_S060.json` · audit: `renders/megawheel_arena/S03/E069_2026-10-11_race25d/SIM_RACE25D_V4_S060_audit.md`
- **Season / seri / seed:** S03 / race25d / 60
- **Tema / narator:** night-rain-countryside / chatterbox:m1
- **Durasi:** 35.65 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → p4+wall; Level 2: Grizzly (monster2) → p3+container; Level 3 (juara): Nitro (f1) → win+meteor; Level 4: Tilly (taxi) → p2
- **Status:** UPLOADED_SCHEDULED 2026-10-24T19:00:00Z (approve 2026-10-11)
- **Antrian:** SCHEDULED 2026-10-24T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/KIZF_hjOXJY

## Ep. 70 — `SIM_SMASH25D_V5_S022`

- **Judul YouTube:** Ice Cream Truck vs Monster Truck vs Police Car vs Sports Car! Who Survives? 💥 | Ep. 70 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S03/E070_2026-10-11_smash25d/SIM_SMASH25D_V5_S022.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S03/E070_2026-10-11_smash25d/SIM_SMASH25D_V5_S022.json` · audit: `renders/megawheel_arena/S03/E070_2026-10-11_smash25d/SIM_SMASH25D_V5_S022_audit.md`
- **Season / seri / seed:** S03 / smash25d / 22
- **Tema / narator:** morning-clear-desert / chatterbox:mw-announcers-m1f1
- **Durasi:** 56.17 s
- **Tokoh dan hasil:** Level 1: Sprinkles (icecream) → p4+ring; Level 2: Rocky (monster) → win; Level 3 (juara): Siren (police) → p2+wreck; Level 4: Zippy (sports) → p3+wreck
- **Status:** UPLOADED_SCHEDULED 2026-10-21T23:00:00Z (approve 2026-10-11)
- **Antrian:** SCHEDULED 2026-10-21T23:00:00Z
- **YouTube:** https://www.youtube.com/shorts/YOg4cwmPHdw

## Ep. 71 — `SIM_SMASH25D_V5_S023`

- **Judul YouTube:** Titan, Rocky, Tilly or Siren? Last Car Standing! 💥 | Ep. 71 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S03/E071_2026-10-11_smash25d/SIM_SMASH25D_V5_S023.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S03/E071_2026-10-11_smash25d/SIM_SMASH25D_V5_S023.json` · audit: `renders/megawheel_arena/S03/E071_2026-10-11_smash25d/SIM_SMASH25D_V5_S023_audit.md`
- **Season / seri / seed:** S03 / smash25d / 23
- **Tema / narator:** sunset-clear-mountains / chatterbox:mw-announcers-m1f1
- **Durasi:** 55.38 s
- **Tokoh dan hasil:** Level 1: Titan (bigrig) → p4+ring; Level 2: Rocky (monster) → p3+wreck; Level 3 (juara): Tilly (taxi) → win; Level 4: Siren (police) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-10-22T23:00:00Z (approve 2026-10-11)
- **Antrian:** SCHEDULED 2026-10-22T23:00:00Z
- **YouTube:** https://www.youtube.com/shorts/diUdJsm2_SM

## Ep. 72 — `SIM_SMASH25D_V5_S024`

- **Judul YouTube:** Can Tiny Zippy Beat a Fire Truck? 💥 | Ep. 72 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S03/E072_2026-10-11_smash25d/SIM_SMASH25D_V5_S024.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S03/E072_2026-10-11_smash25d/SIM_SMASH25D_V5_S024.json` · audit: `renders/megawheel_arena/S03/E072_2026-10-11_smash25d/SIM_SMASH25D_V5_S024_audit.md`
- **Season / seri / seed:** S03 / smash25d / 24
- **Tema / narator:** morning-rain-city / chatterbox:mw-announcers-m1f1
- **Durasi:** 52.32 s
- **Tokoh dan hasil:** Level 1: Hydro (firetruck) → p2+ring; Level 2: Grizzly (monster2) → win; Level 3 (juara): Zippy (sports) → p3+wreck; Level 4: Siren (police) → p4+ring
- **Status:** UPLOADED_SCHEDULED 2026-10-23T23:00:00Z (approve 2026-10-11)
- **Antrian:** SCHEDULED 2026-10-23T23:00:00Z
- **YouTube:** https://www.youtube.com/shorts/ygW5VWZpx1c

## Ep. 73 — `SIM_GAUNTLET_V2_S004`

- **Judul YouTube:** Police Car vs A Gauntlet Of Giant Swinging Balls, Falling Dominoes And More! Can Siren Make It? 💥 | Ep. 73 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S03/E073_2026-10-11_gauntlet/SIM_GAUNTLET_V2_S004.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S03/E073_2026-10-11_gauntlet/SIM_GAUNTLET_V2_S004.json` · audit: `renders/megawheel_arena/S03/E073_2026-10-11_gauntlet/SIM_GAUNTLET_V2_S004_audit.md`
- **Season / seri / seed:** S03 / gauntlet / 4
- **Tema / narator:** morning-clear-beach / chatterbox:m1
- **Durasi:** 49.3 s
- **Tokoh dan hasil:** Level 1: Siren (police) → chop@obs2+broken; Level 2: Titan (bigrig) → rollback@obs0; Level 3 (juara): Nitro (f1) → win
- **Status:** UPLOADED_SCHEDULED 2026-10-24T15:00:00Z (approve 2026-10-11)
- **Antrian:** SCHEDULED 2026-10-24T15:00:00Z
- **YouTube:** https://www.youtube.com/shorts/VFZjvEaUpsc

## Ep. 74 — `SIM_GAUNTLET_V2_S005`

- **Judul YouTube:** Will Siren the Police Car Survive A Gauntlet Of Giant Swinging Balls, Falling Dominoes And More? 💥 | Ep. 74 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S03/E074_2026-10-11_gauntlet/SIM_GAUNTLET_V2_S005.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S03/E074_2026-10-11_gauntlet/SIM_GAUNTLET_V2_S005.json` · audit: `renders/megawheel_arena/S03/E074_2026-10-11_gauntlet/SIM_GAUNTLET_V2_S005_audit.md`
- **Season / seri / seed:** S03 / gauntlet / 5
- **Tema / narator:** noon-clear-city / chatterbox:m1
- **Durasi:** 51.47 s
- **Tokoh dan hasil:** Level 1: Siren (police) → flip@obs1+broken; Level 2: Titan (bigrig) → chop@obs0+broken; Level 3 (juara): Tilly (taxi) → win
- **Status:** UPLOADED_SCHEDULED 2026-10-25T15:00:00Z (approve 2026-10-11)
- **Antrian:** SCHEDULED 2026-10-25T15:00:00Z
- **YouTube:** https://www.youtube.com/shorts/xm-xShnbV_g

## Ep. 75 — `SIM_LAVA_POTHOLES_V2_S028`

- **Judul YouTube:** Taxi vs Giant Lava Potholes! Can Tilly Make It? 🌋🔥 | Ep. 75 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S03/E075_2026-10-11_lava_potholes/SIM_LAVA_POTHOLES_V2_S028.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S03/E075_2026-10-11_lava_potholes/SIM_LAVA_POTHOLES_V2_S028.json` · audit: `renders/megawheel_arena/S03/E075_2026-10-11_lava_potholes/SIM_LAVA_POTHOLES_V2_S028_audit.md`
- **Season / seri / seed:** S03 / lava_potholes / 28
- **Tema / narator:** night-clear-volcano / chatterbox:m1
- **Durasi:** 47.57 s
- **Tokoh dan hasil:** Level 1: Tilly (taxi) → pit@obs0; Level 2: Hydro (firetruck) → pit@obs2; Level 3 (juara): Grizzly (monster2) → win
- **Status:** UPLOADED_SCHEDULED 2026-10-26T15:00:00Z (approve 2026-10-11)
- **Antrian:** SCHEDULED 2026-10-26T15:00:00Z
- **YouTube:** https://www.youtube.com/shorts/lHByBBaLVXo

## Ep. 76 — `SIM_RACE25D_V4_S061`

- **Judul YouTube:** Can Siren Survive the Wall? 🏁 | Ep. 76 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S03/E076_2026-10-11_race25d/SIM_RACE25D_V4_S061.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S03/E076_2026-10-11_race25d/SIM_RACE25D_V4_S061.json` · audit: `renders/megawheel_arena/S03/E076_2026-10-11_race25d/SIM_RACE25D_V4_S061_audit.md`
- **Season / seri / seed:** S03 / race25d / 61
- **Tema / narator:** night-clear-city / chatterbox:f1
- **Durasi:** 35.58 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → p3; Level 2: Rocky (monster) → p2; Level 3 (juara): Tilly (taxi) → win+ramp; Level 4: Siren (police) → p4+wall+dodge_oil
- **Status:** UPLOADED_SCHEDULED 2026-10-25T19:00:00Z (approve 2026-10-11)
- **Antrian:** SCHEDULED 2026-10-25T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/dpIG3zz0nQs

## Ep. 77 — `SIM_RACE25D_V4_S063`

- **Judul YouTube:** Can Tilly Survive the Giant Hammer? 🏁 | Ep. 77 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S03/E077_2026-10-11_race25d/SIM_RACE25D_V4_S063.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S03/E077_2026-10-11_race25d/SIM_RACE25D_V4_S063.json` · audit: `renders/megawheel_arena/S03/E077_2026-10-11_race25d/SIM_RACE25D_V4_S063_audit.md`
- **Season / seri / seed:** S03 / race25d / 63
- **Tema / narator:** morning-clear-mountains / chatterbox:f1
- **Durasi:** 38.92 s
- **Tokoh dan hasil:** Level 1: Sprinkles (icecream) → p3+dodge_crusher; Level 2: Rocky (monster) → p2; Level 3 (juara): Tilly (taxi) → p4+hammer; Level 4: Nitro (f1) → win+ramp
- **Status:** UPLOADED_SCHEDULED 2026-10-26T19:00:00Z (approve 2026-10-11)
- **Antrian:** SCHEDULED 2026-10-26T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/wJRlHjwcgWg

## Ep. 78 — `SIM_SMASH25D_V5_S025`

- **Judul YouTube:** Fire Truck vs Monster Truck vs Sports Car vs Police Car! Who Survives? 💥 | Ep. 78 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S03/E078_2026-10-11_smash25d/SIM_SMASH25D_V5_S025.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S03/E078_2026-10-11_smash25d/SIM_SMASH25D_V5_S025.json` · audit: `renders/megawheel_arena/S03/E078_2026-10-11_smash25d/SIM_SMASH25D_V5_S025_audit.md`
- **Season / seri / seed:** S03 / smash25d / 25
- **Tema / narator:** noon-clear-countryside / chatterbox:mw-announcers-m1f1
- **Durasi:** 50.58 s
- **Tokoh dan hasil:** Level 1: Hydro (firetruck) → p4+ring; Level 2: Grizzly (monster2) → p3+ring; Level 3 (juara): Zippy (sports) → p2+ring; Level 4: Siren (police) → win
- **Status:** UPLOADED_SCHEDULED 2026-10-24T23:00:00Z (approve 2026-10-11)
- **Antrian:** SCHEDULED 2026-10-24T23:00:00Z
- **YouTube:** https://www.youtube.com/shorts/2FRVVI2q_vM

## Ep. 79 — `SIM_SMASH25D_V5_S028`

- **Judul YouTube:** Big Rig vs Monster Truck vs Police Car vs Sports Car! Who Survives? 💥 | Ep. 79 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S03/E079_2026-10-11_smash25d/SIM_SMASH25D_V5_S028.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S03/E079_2026-10-11_smash25d/SIM_SMASH25D_V5_S028.json` · audit: `renders/megawheel_arena/S03/E079_2026-10-11_smash25d/SIM_SMASH25D_V5_S028_audit.md`
- **Season / seri / seed:** S03 / smash25d / 28
- **Tema / narator:** sunset-clear-countryside / chatterbox:mw-announcers-m1f1
- **Durasi:** 51.55 s
- **Tokoh dan hasil:** Level 1: Titan (bigrig) → p4+ring; Level 2: Rocky (monster) → p3+ring; Level 3 (juara): Siren (police) → p2+wreck; Level 4: Zippy (sports) → win
- **Status:** UPLOADED_SCHEDULED 2026-10-25T23:00:00Z (approve 2026-10-11)
- **Antrian:** SCHEDULED 2026-10-25T23:00:00Z
- **YouTube:** https://www.youtube.com/shorts/n7E87OZBYe8

## Ep. 80 — `SIM_SMASH25D_V5_S029`

- **Judul YouTube:** Buster, Grizzly, Tilly or Nitro? Last Car Standing! 💥 | Ep. 80 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S03/E080_2026-10-11_smash25d/SIM_SMASH25D_V5_S029.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S03/E080_2026-10-11_smash25d/SIM_SMASH25D_V5_S029.json` · audit: `renders/megawheel_arena/S03/E080_2026-10-11_smash25d/SIM_SMASH25D_V5_S029_audit.md`
- **Season / seri / seed:** S03 / smash25d / 29
- **Tema / narator:** sunset-clear-beach / chatterbox:mw-announcers-m1f1
- **Durasi:** 56.24 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → win; Level 2: Grizzly (monster2) → p3+ring; Level 3 (juara): Tilly (taxi) → p2+wreck; Level 4: Nitro (f1) → p4+wreck
- **Status:** UPLOADED_SCHEDULED 2026-10-26T23:00:00Z (approve 2026-10-11)
- **Antrian:** SCHEDULED 2026-10-26T23:00:00Z
- **YouTube:** https://www.youtube.com/shorts/trI9Q77SAxU

## Ep. 81 — `SIM_GAUNTLET_V2_S007`

- **Judul YouTube:** Taxi vs A Gauntlet Of Giant Swinging Balls, Falling Dominoes And More! Can Tilly Make It? 💥 | Ep. 81 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S03/E081_2026-10-11_gauntlet/SIM_GAUNTLET_V2_S007.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S03/E081_2026-10-11_gauntlet/SIM_GAUNTLET_V2_S007.json` · audit: `renders/megawheel_arena/S03/E081_2026-10-11_gauntlet/SIM_GAUNTLET_V2_S007_audit.md`
- **Season / seri / seed:** S03 / gauntlet / 7
- **Tema / narator:** morning-clear-mountains / chatterbox:f1
- **Durasi:** 54.1 s
- **Tokoh dan hasil:** Level 1: Tilly (taxi) → flip@obs1; Level 2: Titan (bigrig) → smash@obs2+broken; Level 3 (juara): Nitro (f1) → win
- **Status:** UPLOADED_SCHEDULED 2026-10-27T15:00:00Z (approve 2026-10-11)
- **Antrian:** SCHEDULED 2026-10-27T15:00:00Z
- **YouTube:** https://www.youtube.com/shorts/Mb76nmh0YyM

## Ep. 82 — `SIM_LAVA_POTHOLES_V2_S029`

- **Judul YouTube:** Will Tilly the Taxi Survive Giant Lava Potholes? 🌋🔥 | Ep. 82 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S03/E082_2026-10-11_lava_potholes/SIM_LAVA_POTHOLES_V2_S029.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S03/E082_2026-10-11_lava_potholes/SIM_LAVA_POTHOLES_V2_S029.json` · audit: `renders/megawheel_arena/S03/E082_2026-10-11_lava_potholes/SIM_LAVA_POTHOLES_V2_S029_audit.md`
- **Season / seri / seed:** S03 / lava_potholes / 29
- **Tema / narator:** sunset-clear-volcano / chatterbox:m1
- **Durasi:** 58.33 s
- **Tokoh dan hasil:** Level 1: Tilly (taxi) → pit@obs1; Level 2: Buster (bus) → rollback@obs1+broken; Level 3 (juara): Sprinkles (icecream) → win
- **Status:** UPLOADED_SCHEDULED 2026-10-28T15:00:00Z (approve 2026-10-11)
- **Antrian:** SCHEDULED 2026-10-28T15:00:00Z
- **YouTube:** https://www.youtube.com/shorts/KZNCFqh33go

## Ep. 83 — `SIM_PENDULUM_V2_S004`

- **Judul YouTube:** Race Car vs A Giant Swinging Wrecking Ball! Can Nitro Make It? 💥 | Ep. 83 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S03/E083_2026-10-11_pendulum/SIM_PENDULUM_V2_S004.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S03/E083_2026-10-11_pendulum/SIM_PENDULUM_V2_S004.json` · audit: `renders/megawheel_arena/S03/E083_2026-10-11_pendulum/SIM_PENDULUM_V2_S004_audit.md`
- **Season / seri / seed:** S03 / pendulum / 4
- **Tema / narator:** morning-clear-volcano / chatterbox:m1
- **Durasi:** 57.0 s
- **Tokoh dan hasil:** Level 1: Nitro (f1) → smash@obs2+broken; Level 2: Hydro (firetruck) → smash@obs2+broken; Level 3 (juara): Buster (bus) → win
- **Status:** UPLOADED_SCHEDULED 2026-10-29T15:00:00Z (approve 2026-10-11)
- **Antrian:** SCHEDULED 2026-10-29T15:00:00Z
- **YouTube:** https://www.youtube.com/shorts/XTuIEMNarGE

## Ep. 84 — `SIM_RACE25D_V4_S066`

- **Judul YouTube:** Can Sprinkles Survive Falling Containers? 🏁 | Ep. 84 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S03/E084_2026-10-11_race25d/SIM_RACE25D_V4_S066.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S03/E084_2026-10-11_race25d/SIM_RACE25D_V4_S066.json` · audit: `renders/megawheel_arena/S03/E084_2026-10-11_race25d/SIM_RACE25D_V4_S066_audit.md`
- **Season / seri / seed:** S03 / race25d / 66
- **Tema / narator:** sunset-clear-desert / chatterbox:f1
- **Durasi:** 38.69 s
- **Tokoh dan hasil:** Level 1: Sprinkles (icecream) → p4+container; Level 2: Rocky (monster) → p2+dodge_laser; Level 3 (juara): Zippy (sports) → p3+dragon_ice; Level 4: Nitro (f1) → win
- **Status:** UPLOADED_SCHEDULED 2026-10-27T19:00:00Z (approve 2026-10-11)
- **Antrian:** SCHEDULED 2026-10-27T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/4xdJO93mknM

## Ep. 85 — `SIM_RACE25D_V4_S067`

- **Judul YouTube:** Will Nitro Make It Past the Giant Hammer? 🏁 | Ep. 85 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S03/E085_2026-10-11_race25d/SIM_RACE25D_V4_S067.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S03/E085_2026-10-11_race25d/SIM_RACE25D_V4_S067.json` · audit: `renders/megawheel_arena/S03/E085_2026-10-11_race25d/SIM_RACE25D_V4_S067_audit.md`
- **Season / seri / seed:** S03 / race25d / 67
- **Tema / narator:** night-clear-desert / chatterbox:f1
- **Durasi:** 36.2 s
- **Tokoh dan hasil:** Level 1: Hydro (firetruck) → p3; Level 2: Grizzly (monster2) → p2+ramp; Level 3 (juara): Zippy (sports) → win+lava; Level 4: Nitro (f1) → p4+hammer
- **Status:** UPLOADED_SCHEDULED 2026-10-28T19:00:00Z (approve 2026-10-11)
- **Antrian:** SCHEDULED 2026-10-28T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/cwG86oKxxwQ

## Ep. 86 — `SIM_RACE25D_V4_S068`

- **Judul YouTube:** Can Nitro Survive the Oil Slick? 🏁 | Ep. 86 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S03/E086_2026-10-11_race25d/SIM_RACE25D_V4_S068.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S03/E086_2026-10-11_race25d/SIM_RACE25D_V4_S068.json` · audit: `renders/megawheel_arena/S03/E086_2026-10-11_race25d/SIM_RACE25D_V4_S068_audit.md`
- **Season / seri / seed:** S03 / race25d / 68
- **Tema / narator:** noon-clear-mountains / chatterbox:m1
- **Durasi:** 35.65 s
- **Tokoh dan hasil:** Level 1: Sprinkles (icecream) → p4; Level 2: Rocky (monster) → p2; Level 3 (juara): Zippy (sports) → win+lava+dodge_pothole; Level 4: Nitro (f1) → p3+oil
- **Status:** UPLOADED_SCHEDULED 2026-10-29T19:00:00Z (approve 2026-10-11)
- **Antrian:** SCHEDULED 2026-10-29T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/PsnDA9kn7ig

## Ep. 87 — `SIM_SMASH25D_V5_S030`

- **Judul YouTube:** Can Tiny Zippy Beat a School Bus? 💥 | Ep. 87 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S03/E087_2026-10-11_smash25d/SIM_SMASH25D_V5_S030.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S03/E087_2026-10-11_smash25d/SIM_SMASH25D_V5_S030.json` · audit: `renders/megawheel_arena/S03/E087_2026-10-11_smash25d/SIM_SMASH25D_V5_S030_audit.md`
- **Season / seri / seed:** S03 / smash25d / 30
- **Tema / narator:** morning-rain-countryside / chatterbox:mw-announcers-m1f1
- **Durasi:** 48.81 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → p4+ring; Level 2: Grizzly (monster2) → p2+ring; Level 3 (juara): Zippy (sports) → p3+wreck; Level 4: Siren (police) → win
- **Status:** UPLOADED_SCHEDULED 2026-10-27T23:00:00Z (approve 2026-10-11)
- **Antrian:** SCHEDULED 2026-10-27T23:00:00Z
- **YouTube:** https://www.youtube.com/shorts/i6zipDevoTA

## Ep. 88 — `SIM_SMASH25D_V5_S032`

- **Judul YouTube:** Hydro, Rocky, Zippy or Siren? Last Car Standing! 💥 | Ep. 88 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S03/E088_2026-10-11_smash25d/SIM_SMASH25D_V5_S032.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S03/E088_2026-10-11_smash25d/SIM_SMASH25D_V5_S032.json` · audit: `renders/megawheel_arena/S03/E088_2026-10-11_smash25d/SIM_SMASH25D_V5_S032_audit.md`
- **Season / seri / seed:** S03 / smash25d / 32
- **Tema / narator:** night-clear-desert / chatterbox:mw-announcers-m1f1
- **Durasi:** 49.05 s
- **Tokoh dan hasil:** Level 1: Hydro (firetruck) → p2+ring; Level 2: Rocky (monster) → p3+wreck; Level 3 (juara): Zippy (sports) → win; Level 4: Siren (police) → p4+ring
- **Status:** UPLOADED_SCHEDULED 2026-10-28T23:00:00Z (approve 2026-10-11)
- **Antrian:** SCHEDULED 2026-10-28T23:00:00Z
- **YouTube:** https://www.youtube.com/shorts/8q9Bbk-An5U

## Ep. 89 — `SIM_SMASH25D_V5_S034`

- **Judul YouTube:** Big Rig vs Monster Truck vs Sports Car vs Taxi! Who Survives? 💥 | Ep. 89 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S03/E089_2026-10-11_smash25d/SIM_SMASH25D_V5_S034.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S03/E089_2026-10-11_smash25d/SIM_SMASH25D_V5_S034.json` · audit: `renders/megawheel_arena/S03/E089_2026-10-11_smash25d/SIM_SMASH25D_V5_S034_audit.md`
- **Season / seri / seed:** S03 / smash25d / 34
- **Tema / narator:** noon-rain-city / chatterbox:mw-announcers-m1f1
- **Durasi:** 53.78 s
- **Tokoh dan hasil:** Level 1: Titan (bigrig) → win; Level 2: Grizzly (monster2) → p2+wreck; Level 3 (juara): Zippy (sports) → p4+ring; Level 4: Tilly (taxi) → p3+wreck
- **Status:** UPLOADED_SCHEDULED 2026-10-29T23:00:00Z (approve 2026-10-11)
- **Antrian:** SCHEDULED 2026-10-29T23:00:00Z
- **YouTube:** https://www.youtube.com/shorts/jiixposH0eo

## Ep. 90 — `SIM_POTHOLES_V2_S033`

- **Judul YouTube:** Can Siren the Police Car Survive Giant Potholes? 🚗💥 | Ep. 90 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S03/E090_2026-10-11_potholes/SIM_POTHOLES_V2_S033.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S03/E090_2026-10-11_potholes/SIM_POTHOLES_V2_S033.json` · audit: `renders/megawheel_arena/S03/E090_2026-10-11_potholes/SIM_POTHOLES_V2_S033_audit.md`
- **Season / seri / seed:** S03 / potholes / 33
- **Tema / narator:** noon-clear-mountains / chatterbox:f1
- **Durasi:** 55.3 s
- **Tokoh dan hasil:** Level 1: Siren (police) → stuck@obs1; Level 2: Sprinkles (icecream) → pit@obs0+broken; Level 3 (juara): Hydro (firetruck) → win
- **Status:** UPLOADED_SCHEDULED 2026-10-30T15:00:00Z (approve 2026-10-11)
- **Antrian:** SCHEDULED 2026-10-30T15:00:00Z
- **YouTube:** https://www.youtube.com/shorts/LA5GZDAqS1U

## Ep. 91 — `SIM_BUMPS_V2_S022`

- **Judul YouTube:** Taxi vs Giant Speed Bumps! Can Tilly Make It? 🚗💥 | Ep. 91 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S04/E091_2026-10-11_bumps/SIM_BUMPS_V2_S022.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S04/E091_2026-10-11_bumps/SIM_BUMPS_V2_S022.json` · audit: `renders/megawheel_arena/S04/E091_2026-10-11_bumps/SIM_BUMPS_V2_S022_audit.md`
- **Season / seri / seed:** S04 / bumps / 22
- **Tema / narator:** morning-clear-beach / chatterbox:f1
- **Durasi:** 50.13 s
- **Tokoh dan hasil:** Level 1: Tilly (taxi) → flip@obs2+broken; Level 2: Titan (bigrig) → stuck@obs1; Level 3 (juara): Rocky (monster) → win
- **Status:** UPLOADED_SCHEDULED 2026-10-31T15:00:00Z (approve 2026-10-11)
- **Antrian:** SCHEDULED 2026-10-31T15:00:00Z
- **YouTube:** https://www.youtube.com/shorts/yFWEjAOlIB4

## Ep. 92 — `SIM_RACE25D_V4_S069`

- **Judul YouTube:** Zippy vs Falling Containers! Who Wins the Race? 🏁 | Ep. 92 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S04/E092_2026-10-11_race25d/SIM_RACE25D_V4_S069.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S04/E092_2026-10-11_race25d/SIM_RACE25D_V4_S069.json` · audit: `renders/megawheel_arena/S04/E092_2026-10-11_race25d/SIM_RACE25D_V4_S069_audit.md`
- **Season / seri / seed:** S04 / race25d / 69
- **Tema / narator:** noon-clear-desert / chatterbox:f1
- **Durasi:** 37.48 s
- **Tokoh dan hasil:** Level 1: Sprinkles (icecream) → p3; Level 2: Rocky (monster) → p2; Level 3 (juara): Zippy (sports) → p4+container; Level 4: Nitro (f1) → win+ramp+dodge_wall
- **Status:** UPLOADED_SCHEDULED 2026-10-30T19:00:00Z (approve 2026-10-11)
- **Antrian:** SCHEDULED 2026-10-30T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/dfyq1sts3ZI

## Ep. 93 — `SIM_RACE25D_V4_S070`

- **Judul YouTube:** Can Sprinkles Survive the Oil Slick? 🏁 | Ep. 93 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S04/E093_2026-10-11_race25d/SIM_RACE25D_V4_S070.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S04/E093_2026-10-11_race25d/SIM_RACE25D_V4_S070.json` · audit: `renders/megawheel_arena/S04/E093_2026-10-11_race25d/SIM_RACE25D_V4_S070_audit.md`
- **Season / seri / seed:** S04 / race25d / 70
- **Tema / narator:** night-snow-city / chatterbox:m1
- **Durasi:** 34.79 s
- **Tokoh dan hasil:** Level 1: Sprinkles (icecream) → p3+oil; Level 2: Grizzly (monster2) → p2+dodge_laser; Level 3 (juara): Siren (police) → p4+ufo; Level 4: Nitro (f1) → win
- **Status:** UPLOADED_SCHEDULED 2026-10-31T19:00:00Z (approve 2026-10-11)
- **Antrian:** SCHEDULED 2026-10-31T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/nuWeVdaiJe8

## Ep. 94 — `SIM_SMASH25D_V5_S036`

- **Judul YouTube:** Can Tiny Zippy Beat a School Bus? 💥 | Ep. 94 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S04/E094_2026-10-11_smash25d/SIM_SMASH25D_V5_S036.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S04/E094_2026-10-11_smash25d/SIM_SMASH25D_V5_S036.json` · audit: `renders/megawheel_arena/S04/E094_2026-10-11_smash25d/SIM_SMASH25D_V5_S036_audit.md`
- **Season / seri / seed:** S04 / smash25d / 36
- **Tema / narator:** night-clear-countryside / chatterbox:mw-announcers-m1f1
- **Durasi:** 51.18 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → p2+ring; Level 2: Rocky (monster) → p4+ring; Level 3 (juara): Zippy (sports) → win; Level 4: Siren (police) → p3+ring
- **Status:** UPLOADED_SCHEDULED 2026-10-30T23:00:00Z (approve 2026-10-11)
- **Antrian:** SCHEDULED 2026-10-30T23:00:00Z
- **YouTube:** https://www.youtube.com/shorts/ec1zc5iboQE

## Ep. 95 — `SIM_SMASH25D_V5_S037`

- **Judul YouTube:** School Bus vs Monster Truck vs Taxi vs Race Car! Who Survives? 💥 | Ep. 95 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S04/E095_2026-10-11_smash25d/SIM_SMASH25D_V5_S037.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S04/E095_2026-10-11_smash25d/SIM_SMASH25D_V5_S037.json` · audit: `renders/megawheel_arena/S04/E095_2026-10-11_smash25d/SIM_SMASH25D_V5_S037_audit.md`
- **Season / seri / seed:** S04 / smash25d / 37
- **Tema / narator:** morning-clear-beach / chatterbox:mw-announcers-m1f1
- **Durasi:** 54.25 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → p2+wreck; Level 2: Grizzly (monster2) → p3+wreck; Level 3 (juara): Tilly (taxi) → win; Level 4: Nitro (f1) → p4+ring
- **Status:** UPLOADED_SCHEDULED 2026-10-31T23:00:00Z (approve 2026-10-11)
- **Antrian:** SCHEDULED 2026-10-31T23:00:00Z
- **YouTube:** https://www.youtube.com/shorts/S6FoCd1kejM

## Ep. 96 — `SIM_DOMINO_V2_S003`

- **Judul YouTube:** Can Siren the Police Car Survive A Wave Of Giant Falling Dominoes? 🁢 | Ep. 96 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S04/E096_2026-10-11_domino/SIM_DOMINO_V2_S003.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S04/E096_2026-10-11_domino/SIM_DOMINO_V2_S003.json` · audit: `renders/megawheel_arena/S04/E096_2026-10-11_domino/SIM_DOMINO_V2_S003_audit.md`
- **Season / seri / seed:** S04 / domino / 3
- **Tema / narator:** sunset-clear-beach / chatterbox:f1
- **Durasi:** 50.07 s
- **Tokoh dan hasil:** Level 1: Siren (police) → chop@obs1+broken; Level 2: Titan (bigrig) → chop@obs0+broken; Level 3 (juara): Tilly (taxi) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-01T16:00:00Z (approve 2026-10-11)
- **Antrian:** SCHEDULED 2026-11-01T16:00:00Z
- **YouTube:** https://www.youtube.com/shorts/uHkmWJYEZvA

## Ep. 97 — `SIM_PINBALL_V2_S006`

- **Judul YouTube:** Can Zippy the Sports Car Survive Giant Pinball Bumpers Over A Lava Pit? 🔴 | Ep. 97 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S04/E097_2026-10-11_pinball/SIM_PINBALL_V2_S006.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S04/E097_2026-10-11_pinball/SIM_PINBALL_V2_S006.json` · audit: `renders/megawheel_arena/S04/E097_2026-10-11_pinball/SIM_PINBALL_V2_S006_audit.md`
- **Season / seri / seed:** S04 / pinball / 6
- **Tema / narator:** sunset-clear-volcano / chatterbox:m1
- **Durasi:** 57.5 s
- **Tokoh dan hasil:** Level 1: Zippy (sports) → pit@obs1+broken; Level 2: Hydro (firetruck) → pit@obs0+broken; Level 3 (juara): Titan (bigrig) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-02T16:00:00Z (approve 2026-10-11)
- **Antrian:** SCHEDULED 2026-11-02T16:00:00Z
- **YouTube:** https://www.youtube.com/shorts/SaMAPLv7ErM

## Ep. 98 — `SIM_DUNGEON_V2_S026`

- **Judul YouTube:** Will Zippy the Sports Car Survive Deadly Dungeon Traps? 🪓🌋 NEW 3D Graphics | Ep. 98 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S04/E098_2026-10-11_dungeon/SIM_DUNGEON_V2_S026.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S04/E098_2026-10-11_dungeon/SIM_DUNGEON_V2_S026.json` · audit: `renders/megawheel_arena/S04/E098_2026-10-11_dungeon/SIM_DUNGEON_V2_S026_audit.md`
- **Season / seri / seed:** S04 / dungeon / 26
- **Tema / narator:** night-clear-volcano / chatterbox:m1
- **Durasi:** 50.1 s
- **Tokoh dan hasil:** Level 1: Zippy (sports) → chop@obs0+broken; Level 2: Sprinkles (icecream) → smash@obs1+broken; Level 3 (juara): Buster (bus) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-03T16:00:00Z (approve 2026-10-11)
- **Antrian:** SCHEDULED 2026-11-03T16:00:00Z
- **YouTube:** https://www.youtube.com/shorts/MsN81LV_nP4

## Ep. 99 — `SIM_DUNGEON_V2_S029`

- **Judul YouTube:** Will Siren the Police Car Survive Deadly Dungeon Traps? 🪓🌋 NEW 3D Graphics | Ep. 99 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S04/E099_2026-10-11_dungeon/SIM_DUNGEON_V2_S029.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S04/E099_2026-10-11_dungeon/SIM_DUNGEON_V2_S029.json` · audit: `renders/megawheel_arena/S04/E099_2026-10-11_dungeon/SIM_DUNGEON_V2_S029_audit.md`
- **Season / seri / seed:** S04 / dungeon / 29
- **Tema / narator:** sunset-clear-volcano / chatterbox:m1
- **Durasi:** 51.27 s
- **Tokoh dan hasil:** Level 1: Siren (police) → pit@obs2; Level 2: Titan (bigrig) → chop@obs0+broken; Level 3 (juara): Nitro (f1) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-10T16:00:00Z (approve 2026-10-11)
- **Antrian:** SCHEDULED 2026-11-09T23:23:30Z
- **YouTube:** https://www.youtube.com/shorts/-AXUqUCBwBk

## Ep. 100 — `SIM_DUNGEON_V2_S031`

- **Judul YouTube:** Sports Car vs Deadly Dungeon Traps! Can Zippy Make It? 🪓🌋 NEW 3D Graphics | Ep. 100 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S04/E100_2026-10-11_dungeon/SIM_DUNGEON_V2_S031.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S04/E100_2026-10-11_dungeon/SIM_DUNGEON_V2_S031.json` · audit: `renders/megawheel_arena/S04/E100_2026-10-11_dungeon/SIM_DUNGEON_V2_S031_audit.md`
- **Season / seri / seed:** S04 / dungeon / 31
- **Tema / narator:** noon-clear-volcano / chatterbox:f1
- **Durasi:** 57.9 s
- **Tokoh dan hasil:** Level 1: Zippy (sports) → smash@obs1+broken; Level 2: Hydro (firetruck) → pit@obs2+broken; Level 3 (juara): Nitro (f1) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-17T16:00:00Z (approve 2026-10-11)
- **Antrian:** SCHEDULED 2026-11-16T16:00:00Z
- **YouTube:** https://www.youtube.com/shorts/30CLnhlfxQI

## Ep. 101 — `SIM_DUNGEON_V2_S032`

- **Judul YouTube:** Will Tilly the Taxi Survive Deadly Dungeon Traps? 🪓🌋 NEW 3D Graphics | Ep. 101 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S04/E101_2026-10-11_dungeon/SIM_DUNGEON_V2_S032.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S04/E101_2026-10-11_dungeon/SIM_DUNGEON_V2_S032.json` · audit: `renders/megawheel_arena/S04/E101_2026-10-11_dungeon/SIM_DUNGEON_V2_S032_audit.md`
- **Season / seri / seed:** S04 / dungeon / 32
- **Tema / narator:** morning-clear-volcano / chatterbox:f1
- **Durasi:** 57.9 s
- **Tokoh dan hasil:** Level 1: Tilly (taxi) → rollback@obs2+broken; Level 2: Buster (bus) → chop@obs0+broken; Level 3 (juara): Sprinkles (icecream) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-24T16:00:00Z (approve 2026-10-11)
- **Antrian:** SCHEDULED 2026-11-23T16:00:00Z
- **YouTube:** https://www.youtube.com/shorts/zxPurjmlF6w

## Ep. 102 — `SIM_DUNGEON_V2_S038`

- **Judul YouTube:** Can Zippy the Sports Car Survive 5 Deadly Dungeon Traps? 🌋🪓 NEW 3D Graphics | Ep. 102 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S04/E102_2026-10-19_dungeon/SIM_DUNGEON_V2_S038.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S04/E102_2026-10-19_dungeon/SIM_DUNGEON_V2_S038.json` · audit: `renders/megawheel_arena/S04/E102_2026-10-19_dungeon/SIM_DUNGEON_V2_S038_audit.md`
- **Season / seri / seed:** S04 / dungeon / 38
- **Tema / narator:** sunset-clear-volcano / chatterbox:m1
- **Durasi:** 53.33 s
- **Tokoh dan hasil:** Level 1: Tilly (taxi) → pit@obs2+broken; Level 2: Titan (bigrig) → chop@obs0+broken; Level 3 (juara): Zippy (sports) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-01T16:00:00Z (approve 2026-10-20)
- **Antrian:** SCHEDULED 2026-11-30T16:00:00Z
- **YouTube:** https://www.youtube.com/shorts/U3oGHMwFI0I

## Ep. 103 — `SIM_SPLASH_V2_S013`

- **Judul YouTube:** Cars VS Giant Water Pit: Can Rocky Survive Rainy City? 💦🌧️ NEW 3D Graphics | Ep. 103 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S04/E103_2026-10-19_splash/SIM_SPLASH_V2_S013.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S04/E103_2026-10-19_splash/SIM_SPLASH_V2_S013.json` · audit: `renders/megawheel_arena/S04/E103_2026-10-19_splash/SIM_SPLASH_V2_S013_audit.md`
- **Season / seri / seed:** S04 / splash / 13
- **Tema / narator:** noon-rain-city / chatterbox:f1
- **Durasi:** 59.7 s
- **Tokoh dan hasil:** Level 1: Siren (police) → crash@obs2+broken; Level 2: Hydro (firetruck) → pit@obs0+broken; Level 3 (juara): Rocky (monster) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-04T16:00:00Z (approve 2026-10-20)
- **Antrian:** SCHEDULED 2026-11-04T16:00:00Z
- **YouTube:** https://www.youtube.com/shorts/qLmoNh8nyEU

## Ep. 104 — `MW_SPLASH_3D_S021`

- **Judul YouTube:** Can Siren the Police Car Survive Slippery Splash Zone? 💦🚗 | Ep. 104 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S04/E104_2026-10-22_splash/MW_SPLASH_3D_S021.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S04/E104_2026-10-22_splash/MW_SPLASH_3D_S021.json` · audit: `renders/megawheel_arena/S04/E104_2026-10-22_splash/MW_SPLASH_3D_S021_audit.md`
- **Season / seri / seed:** S04 / splash / 21
- **Tema / narator:** night-clear-city / chatterbox:m1
- **Durasi:** 57.0 s
- **Tokoh dan hasil:** Level 1: Siren (police) → crash@obs1+broken; Level 2: Sprinkles (icecream) → crash@obs1+broken; Level 3 (juara): Buster (bus) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-05T16:00:00Z (approve 2026-10-22)
- **Antrian:** SCHEDULED 2026-11-05T16:00:00Z
- **YouTube:** https://www.youtube.com/shorts/0qVPxSCaBUI

## Ep. 105 — `MW_RACE_3D_S071`

- **Judul YouTube:** We Went 3D! 🔥 Can Titan Survive Falling Containers? | Ep. 105 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S04/E105_2026-11-03_race25d/MW_RACE_3D_S071.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S04/E105_2026-11-03_race25d/MW_RACE_3D_S071.json` · audit: `renders/megawheel_arena/S04/E105_2026-11-03_race25d/MW_RACE_3D_S071_audit.md`
- **Season / seri / seed:** S04 / race25d / 71
- **Tema / narator:** sunset-clear-desert / chatterbox:f1
- **Durasi:** 32.87 s
- **Tokoh dan hasil:** Level 1: Titan (bigrig) → p4+container; Level 2: Grizzly (monster2) → p2; Level 3 (juara): Tilly (taxi) → win+dodge_pothole; Level 4: Nitro (f1) → p3+ufo
- **Status:** UPLOADED_SCHEDULED 2026-11-03T20:00:00Z (approve 2026-11-03)
- **Antrian:** SCHEDULED 2026-11-03T20:00:00Z
- **YouTube:** https://www.youtube.com/shorts/CmFaZq12F6c

## Ep. 106 — `MW_RACE_3D_S072`

- **Judul YouTube:** Nitro vs Falling Containers! Who Wins the Race? 🏁 NEW 3D Graphics | Ep. 106 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S04/E106_2026-11-04_race25d/MW_RACE_3D_S072.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S04/E106_2026-11-04_race25d/MW_RACE_3D_S072.json` · audit: `renders/megawheel_arena/S04/E106_2026-11-04_race25d/MW_RACE_3D_S072_audit.md`
- **Season / seri / seed:** S04 / race25d / 72
- **Tema / narator:** morning-clear-beach / 
- **Durasi:** 34.47 s
- **Tokoh dan hasil:** Level 1: Sprinkles (icecream) → p4+ufo; Level 2: Rocky (monster) → p3+dragon_ice; Level 3 (juara): Nitro (f1) → p2+container; Level 4: Siren (police) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-04T20:00:00Z (approve 2026-11-04)
- **Antrian:** SCHEDULED 2026-11-04T20:00:00Z
- **YouTube:** https://www.youtube.com/shorts/yEIw_K4Fswo

## Ep. 107 — `MW_RACE_3D_S217`

- **Judul YouTube:** Tilly vs Falling Containers! Who Wins the Race? 🏁 NEW 3D Graphics | Ep. 107 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S04/E107_2026-11-04_race25d/MW_RACE_3D_S217.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S04/E107_2026-11-04_race25d/MW_RACE_3D_S217.json` · audit: `renders/megawheel_arena/S04/E107_2026-11-04_race25d/MW_RACE_3D_S217_audit.md`
- **Season / seri / seed:** S04 / race25d / 217
- **Tema / narator:** night-clear-beach / 
- **Durasi:** 33.83 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → win; Level 2: Rocky (monster) → p2+laser; Level 3 (juara): Tilly (taxi) → p4+container; Level 4: Nitro (f1) → p3+dragon_fire
- **Status:** UPLOADED_SCHEDULED 2026-11-05T20:00:00Z (approve 2026-11-04)
- **Antrian:** SCHEDULED 2026-11-05T20:00:00Z
- **YouTube:** https://www.youtube.com/shorts/GWJc_r7ZF-Q

## Ep. 108 — `MW_RACE_3D_S088`

- **Judul YouTube:** Can Rocky Survive Falling Containers? 🏁 NEW 3D Graphics | Ep. 108 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S04/E108_2026-11-04_race25d/MW_RACE_3D_S088.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S04/E108_2026-11-04_race25d/MW_RACE_3D_S088.json` · audit: `renders/megawheel_arena/S04/E108_2026-11-04_race25d/MW_RACE_3D_S088_audit.md`
- **Season / seri / seed:** S04 / race25d / 88
- **Tema / narator:** morning-rain-countryside / 
- **Durasi:** 33.9 s
- **Tokoh dan hasil:** Level 1: Sprinkles (icecream) → win; Level 2: Rocky (monster) → p4+container; Level 3 (juara): Siren (police) → p2+meteor; Level 4: Zippy (sports) → p3+dragon_ice
- **Status:** UPLOADED_SCHEDULED 2026-11-06T20:00:00Z (approve 2026-11-04)
- **Antrian:** SCHEDULED 2026-11-06T20:00:00Z
- **YouTube:** https://www.youtube.com/shorts/MTlsgscsj3Q

## Ep. 109 — `MW_RACE_3D_S108`

- **Judul YouTube:** Will Nitro Make It Past Falling Containers? 🏁 NEW 3D Graphics | Ep. 109 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S04/E109_2026-11-04_race25d/MW_RACE_3D_S108.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S04/E109_2026-11-04_race25d/MW_RACE_3D_S108.json` · audit: `renders/megawheel_arena/S04/E109_2026-11-04_race25d/MW_RACE_3D_S108_audit.md`
- **Season / seri / seed:** S04 / race25d / 108
- **Tema / narator:** sunset-rain-city / 
- **Durasi:** 34.9 s
- **Tokoh dan hasil:** Level 1: Sprinkles (icecream) → p2+pothole; Level 2: Grizzly (monster2) → win; Level 3 (juara): Nitro (f1) → p3+container; Level 4: Tilly (taxi) → p4+dragon_ice
- **Status:** UPLOADED_SCHEDULED 2026-11-07T20:00:00Z (approve 2026-11-04)
- **Antrian:** SCHEDULED 2026-11-07T20:00:00Z
- **YouTube:** https://www.youtube.com/shorts/NJk3DdYJBmo

## Ep. 110 — `MW_SMASH_3D_S062_R2`

- **Judul YouTube:** 4 Cars Enter the Ice Arena! Who Survives? 💥 NEW 3D Graphics | Ep. 110 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S04/E110_2026-11-04_smash25d/MW_SMASH_3D_S062_R2.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S04/E110_2026-11-04_smash25d/MW_SMASH_3D_S062_R2.json` · audit: `renders/megawheel_arena/S04/E110_2026-11-04_smash25d/MW_SMASH_3D_S062_R2_audit.md`
- **Season / seri / seed:** S04 / smash25d / 62
- **Tema / narator:** noon-clear-mountains / 
- **Durasi:** 58.23 s
- **Tokoh dan hasil:** Level 1: Hydro (firetruck) → win; Level 2: Grizzly (monster2) → p4+wreck; Level 3 (juara): Tilly (taxi) → p3+wreck; Level 4: Zippy (sports) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-11-05T00:00:00Z (approve 2026-11-04)
- **Antrian:** SCHEDULED 2026-11-05T00:00:00Z
- **YouTube:** https://www.youtube.com/shorts/UTVc7gPmdkI

## Ep. 111 — `MW_SMASH_3D_S043_R2`

- **Judul YouTube:** 4 Cars Enter the Lava Arena! Who Survives? 💥 NEW 3D Graphics | Ep. 111 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S04/E111_2026-11-04_smash25d/MW_SMASH_3D_S043_R2.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S04/E111_2026-11-04_smash25d/MW_SMASH_3D_S043_R2.json` · audit: `renders/megawheel_arena/S04/E111_2026-11-04_smash25d/MW_SMASH_3D_S043_R2_audit.md`
- **Season / seri / seed:** S04 / smash25d / 43
- **Tema / narator:** night-rain-countryside / 
- **Durasi:** 56.93 s
- **Tokoh dan hasil:** Level 1: Titan (bigrig) → p4+wreck; Level 2: Rocky (monster) → win; Level 3 (juara): Zippy (sports) → p3+wreck; Level 4: Tilly (taxi) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-11-06T00:00:00Z (approve 2026-11-04)
- **Antrian:** SCHEDULED 2026-11-06T00:00:00Z
- **YouTube:** https://www.youtube.com/shorts/_VvjsGfjf0s

## Ep. 112 — `MW_SMASH_3D_S039_R2`

- **Judul YouTube:** 4 Cars Enter the Mud Arena! Who Survives? 💥 NEW 3D Graphics | Ep. 112 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S04/E112_2026-11-04_smash25d/MW_SMASH_3D_S039_R2.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S04/E112_2026-11-04_smash25d/MW_SMASH_3D_S039_R2.json` · audit: `renders/megawheel_arena/S04/E112_2026-11-04_smash25d/MW_SMASH_3D_S039_R2_audit.md`
- **Season / seri / seed:** S04 / smash25d / 39
- **Tema / narator:** morning-clear-desert / 
- **Durasi:** 58.7 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → win; Level 2: Grizzly (monster2) → p4+wreck; Level 3 (juara): Siren (police) → p3+wreck; Level 4: Nitro (f1) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-11-07T00:00:00Z (approve 2026-11-04)
- **Antrian:** SCHEDULED 2026-11-07T00:00:00Z
- **YouTube:** https://www.youtube.com/shorts/TK2avDRy0aM

## Ep. 113 — `MW_BUMPS_3D_S040`

- **Judul YouTube:** Can Tilly Survive Giant Speed Bumps? 🚗💥 NEW 3D Graphics | Ep. 113 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S04/E113_2026-11-05_bumps/MW_BUMPS_3D_S040.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S04/E113_2026-11-05_bumps/MW_BUMPS_3D_S040.json` · audit: `renders/megawheel_arena/S04/E113_2026-11-05_bumps/MW_BUMPS_3D_S040_audit.md`
- **Season / seri / seed:** S04 / bumps / 40
- **Tema / narator:** noon-clear-countryside / 
- **Durasi:** 51.7 s
- **Tokoh dan hasil:** Level 1: Tilly (taxi) → flip@obs0; Level 2: Titan (bigrig) → stuck@obs1; Level 3 (juara): Grizzly (monster2) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-06T16:00:00Z (approve 2026-11-05)
- **Antrian:** SCHEDULED 2026-11-06T16:00:00Z
- **YouTube:** https://www.youtube.com/shorts/M-eAqay4M4Q

## Ep. 114 — `MW_POTHOLES_3D_S041`

- **Judul YouTube:** Will Zippy the Sports Car Survive Giant Potholes? 🚗💥 NEW 3D Graphics | Ep. 114 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S04/E114_2026-11-05_potholes/MW_POTHOLES_3D_S041.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S04/E114_2026-11-05_potholes/MW_POTHOLES_3D_S041.json` · audit: `renders/megawheel_arena/S04/E114_2026-11-05_potholes/MW_POTHOLES_3D_S041_audit.md`
- **Season / seri / seed:** S04 / potholes / 41
- **Tema / narator:** night-clear-mountains / 
- **Durasi:** 47.57 s
- **Tokoh dan hasil:** Level 1: Zippy (sports) → pit@obs0; Level 2: Hydro (firetruck) → stuck@obs1; Level 3 (juara): Titan (bigrig) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-07T16:00:00Z (approve 2026-11-05)
- **Antrian:** SCHEDULED 2026-11-07T16:00:00Z
- **YouTube:** https://www.youtube.com/shorts/mzSJunAcKWU

## Ep. 115 — `MW_LAVA_3D_S043`

- **Judul YouTube:** Race Car vs Erupting Lava Road! Can Nitro Make It? 🌋🔥 NEW 3D Graphics | Ep. 115 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S04/E115_2026-11-05_lava/MW_LAVA_3D_S043.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S04/E115_2026-11-05_lava/MW_LAVA_3D_S043.json` · audit: `renders/megawheel_arena/S04/E115_2026-11-05_lava/MW_LAVA_3D_S043_audit.md`
- **Season / seri / seed:** S04 / lava / 43
- **Tema / narator:** morning-clear-volcano / 
- **Durasi:** 49.9 s
- **Tokoh dan hasil:** Level 1: Nitro (f1) → pit@obs0; Level 2: Buster (bus) → rollback@obs1; Level 3 (juara): Hydro (firetruck) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-08T16:00:00Z (approve 2026-11-05)
- **Antrian:** SCHEDULED 2026-11-08T16:00:00Z
- **YouTube:** https://www.youtube.com/shorts/W5fQ0Cj2Abs

## Ep. 116 — `MW_POTHOLES_3D_S124`

- **Judul YouTube:** Can Tilly Survive Giant Potholes? 🚗💥 NEW 3D Graphics | Ep. 116 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S04/E116_2026-11-05_potholes/MW_POTHOLES_3D_S124.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S04/E116_2026-11-05_potholes/MW_POTHOLES_3D_S124.json` · audit: `renders/megawheel_arena/S04/E116_2026-11-05_potholes/MW_POTHOLES_3D_S124_audit.md`
- **Season / seri / seed:** S04 / potholes / 124
- **Tema / narator:** night-snow-mountains / 
- **Durasi:** 52.4 s
- **Tokoh dan hasil:** Level 1: Tilly (taxi) → rollback@obs0; Level 2: Titan (bigrig) → stuck@obs1; Level 3 (juara): Buster (bus) → win
- **Status:** DELETED_FROM_YOUTUBE (approve 2026-11-05)
- **Antrian:** DELETED 2026-11-09T16:00:00Z
- **YouTube:** https://www.youtube.com/shorts/sFB6TsArNw0

## Ep. 117 — `MW_SPLASH_3D_S121`

- **Judul YouTube:** Taxi vs Slippery Splash Zone! Can Tilly Make It? 💦🚗 NEW 3D Graphics | Ep. 117 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S04/E117_2026-11-05_splash/MW_SPLASH_3D_S121.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S04/E117_2026-11-05_splash/MW_SPLASH_3D_S121.json` · audit: `renders/megawheel_arena/S04/E117_2026-11-05_splash/MW_SPLASH_3D_S121_audit.md`
- **Season / seri / seed:** S04 / splash / 121
- **Tema / narator:** morning-clear-countryside / 
- **Durasi:** 57.6 s
- **Tokoh dan hasil:** Level 1: Tilly (taxi) → crash@obs0; Level 2: Sprinkles (icecream) → rollback@obs1; Level 3 (juara): Rocky (monster) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-11T16:00:00Z (approve 2026-11-08)
- **Antrian:** SCHEDULED 2026-11-10T16:00:00Z
- **YouTube:** https://www.youtube.com/shorts/tjQbP65Qmew

## Ep. 118 — `MW_RACE_3D_S237`

- **Judul YouTube:** Buster vs the Giant Hammer! Who Wins the Race? 🏁 NEW 3D Graphics | Ep. 118 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S04/E118_2026-11-07_race25d/MW_RACE_3D_S237.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S04/E118_2026-11-07_race25d/MW_RACE_3D_S237.json` · audit: `renders/megawheel_arena/S04/E118_2026-11-07_race25d/MW_RACE_3D_S237_audit.md`
- **Season / seri / seed:** S04 / race25d / 237
- **Tema / narator:** noon-clear-desert / 
- **Durasi:** 34.23 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → p4+hammer; Level 2: Grizzly (monster2) → p2+dodge; Level 3 (juara): Siren (police) → p3+oil; Level 4: Zippy (sports) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-08T20:00:00Z (approve 2026-11-08)
- **Antrian:** SCHEDULED 2026-11-08T20:00:00Z
- **YouTube:** https://www.youtube.com/shorts/FfqULpJd2cA

## Ep. 119 — `MW_RACE_3D_S379`

- **Judul YouTube:** Will Siren Make It Past the Giant Hammer? 🏁 NEW 3D Graphics | Ep. 119 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S04/E119_2026-11-07_race25d/MW_RACE_3D_S379.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S04/E119_2026-11-07_race25d/MW_RACE_3D_S379.json` · audit: `renders/megawheel_arena/S04/E119_2026-11-07_race25d/MW_RACE_3D_S379_audit.md`
- **Season / seri / seed:** S04 / race25d / 379
- **Tema / narator:** noon-clear-beach / 
- **Durasi:** 33.87 s
- **Tokoh dan hasil:** Level 1: Hydro (firetruck) → win; Level 2: Grizzly (monster2) → p2+laser; Level 3 (juara): Siren (police) → p3+hammer; Level 4: Tilly (taxi) → p4+dragon_ice
- **Status:** UPLOADED_SCHEDULED 2026-11-09T20:00:00Z (approve 2026-11-08)
- **Antrian:** SCHEDULED 2026-11-09T20:00:00Z
- **YouTube:** https://www.youtube.com/shorts/HrtpeinSfxY

## Ep. 120 — `MW_RACE_3D_S381`

- **Judul YouTube:** Will Zippy Make It Past the Oil Slick? 🏁 NEW 3D Graphics | Ep. 120 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S04/E120_2026-11-07_race25d/MW_RACE_3D_S381.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S04/E120_2026-11-07_race25d/MW_RACE_3D_S381.json` · audit: `renders/megawheel_arena/S04/E120_2026-11-07_race25d/MW_RACE_3D_S381_audit.md`
- **Season / seri / seed:** S04 / race25d / 381
- **Tema / narator:** sunset-clear-city / 
- **Durasi:** 35.47 s
- **Tokoh dan hasil:** Level 1: Hydro (firetruck) → p4+wall; Level 2: Rocky (monster) → win; Level 3 (juara): Siren (police) → p3+dragon_fire; Level 4: Zippy (sports) → p2+oil
- **Status:** UPLOADED_SCHEDULED 2026-11-10T20:00:00Z (approve 2026-11-08)
- **Antrian:** SCHEDULED 2026-11-10T20:00:00Z
- **YouTube:** https://www.youtube.com/shorts/IemgtFt_1Ts

## Ep. 121 — `MW_RACE_3D_S528`

- **Judul YouTube:** Siren Meets Falling Containers! Who Wins the Race? 🏁 NEW 3D Graphics | Ep. 121 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S05/E121_2026-11-07_race25d/MW_RACE_3D_S528.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S05/E121_2026-11-07_race25d/MW_RACE_3D_S528.json` · audit: `renders/megawheel_arena/S05/E121_2026-11-07_race25d/MW_RACE_3D_S528_audit.md`
- **Season / seri / seed:** S05 / race25d / 528
- **Tema / narator:** sunset-clear-desert / 
- **Durasi:** 33.71 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → p3+laser; Level 2: Rocky (monster) → p2+meteor; Level 3 (juara): Siren (police) → p4+container; Level 4: Nitro (f1) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-11T20:00:00Z (approve 2026-11-08)
- **Antrian:** SCHEDULED 2026-11-11T20:00:00Z
- **YouTube:** https://www.youtube.com/shorts/xQLXPQbK73Q

## Ep. 122 — `MW_SMASH_3D_S048`

- **Judul YouTube:** 4 Cars Enter the Sea Arena! Who Survives? 💥 NEW 3D Graphics | Ep. 122 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S05/E122_2026-11-05_smash25d/MW_SMASH_3D_S048.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S05/E122_2026-11-05_smash25d/MW_SMASH_3D_S048.json` · audit: `renders/megawheel_arena/S05/E122_2026-11-05_smash25d/MW_SMASH_3D_S048_audit.md`
- **Season / seri / seed:** S05 / smash25d / 48
- **Tema / narator:** sunset-clear-mountains / 
- **Durasi:** 56.37 s
- **Tokoh dan hasil:** Level 1: Hydro (firetruck) → p4+wreck; Level 2: Grizzly (monster2) → p3+wreck; Level 3 (juara): Siren (police) → win; Level 4: Zippy (sports) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-11-09T00:00:00Z (approve 2026-11-08)
- **Antrian:** SCHEDULED 2026-11-09T00:00:00Z
- **YouTube:** https://www.youtube.com/shorts/f1yKrndR86w

## Ep. 123 — `MW_SMASH_3D_S073`

- **Judul YouTube:** Titan, Rocky, Nitro or Tilly? Last Car Standing! 💥 NEW 3D Graphics | Ep. 123 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S05/E123_2026-11-05_smash25d/MW_SMASH_3D_S073.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S05/E123_2026-11-05_smash25d/MW_SMASH_3D_S073.json` · audit: `renders/megawheel_arena/S05/E123_2026-11-05_smash25d/MW_SMASH_3D_S073_audit.md`
- **Season / seri / seed:** S05 / smash25d / 73
- **Tema / narator:** noon-clear-beach / 
- **Durasi:** 56.77 s
- **Tokoh dan hasil:** Level 1: Titan (bigrig) → win; Level 2: Rocky (monster) → p4+wreck; Level 3 (juara): Nitro (f1) → p3+wreck; Level 4: Tilly (taxi) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-11-10T00:00:00Z (approve 2026-11-08)
- **Antrian:** SCHEDULED 2026-11-10T00:00:00Z
- **YouTube:** https://www.youtube.com/shorts/1hpNM4IhFno

## Ep. 124 — `MW_SMASH_3D_S104`

- **Judul YouTube:** Titan, Grizzly, Nitro or Zippy? Last Car Standing! 💥 NEW 3D Graphics | Ep. 124 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S05/E124_2026-11-05_smash25d/MW_SMASH_3D_S104.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S05/E124_2026-11-05_smash25d/MW_SMASH_3D_S104.json` · audit: `renders/megawheel_arena/S05/E124_2026-11-05_smash25d/MW_SMASH_3D_S104_audit.md`
- **Season / seri / seed:** S05 / smash25d / 104
- **Tema / narator:** night-clear-desert / 
- **Durasi:** 56.93 s
- **Tokoh dan hasil:** Level 1: Titan (bigrig) → p4+wreck; Level 2: Grizzly (monster2) → p3+wreck; Level 3 (juara): Nitro (f1) → win; Level 4: Zippy (sports) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-11-11T00:00:00Z (approve 2026-11-08)
- **Antrian:** SCHEDULED 2026-11-11T00:00:00Z
- **YouTube:** https://www.youtube.com/shorts/vWLM-GWwbwI

## Ep. 125 — `MW_SMASH_3D_S109`

- **Judul YouTube:** Sprinkles, Rocky, Zippy or Nitro? Last Car Standing! 💥 NEW 3D Graphics | Ep. 125 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S05/E125_2026-11-05_smash25d/MW_SMASH_3D_S109.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S05/E125_2026-11-05_smash25d/MW_SMASH_3D_S109.json` · audit: `renders/megawheel_arena/S05/E125_2026-11-05_smash25d/MW_SMASH_3D_S109_audit.md`
- **Season / seri / seed:** S05 / smash25d / 109
- **Tema / narator:** morning-rain-countryside / 
- **Durasi:** 55.07 s
- **Tokoh dan hasil:** Level 1: Sprinkles (icecream) → win; Level 2: Rocky (monster) → p4+wreck; Level 3 (juara): Zippy (sports) → p3+wreck; Level 4: Nitro (f1) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-11-12T00:00:00Z (approve 2026-11-08)
- **Antrian:** SCHEDULED 2026-11-12T00:00:00Z
- **YouTube:** https://www.youtube.com/shorts/-bzDMtN-75s

## Ep. 126 — `MW_SMASH_3D_S140`

- **Judul YouTube:** Sprinkles, Grizzly, Tilly or Siren? Last Car Standing! 💥 NEW 3D Graphics | Ep. 126 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S05/E126_2026-11-05_smash25d/MW_SMASH_3D_S140.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S05/E126_2026-11-05_smash25d/MW_SMASH_3D_S140.json` · audit: `renders/megawheel_arena/S05/E126_2026-11-05_smash25d/MW_SMASH_3D_S140_audit.md`
- **Season / seri / seed:** S05 / smash25d / 140
- **Tema / narator:** night-rain-city / 
- **Durasi:** 57.43 s
- **Tokoh dan hasil:** Level 1: Sprinkles (icecream) → p4+wreck; Level 2: Grizzly (monster2) → win; Level 3 (juara): Tilly (taxi) → p3+wreck; Level 4: Siren (police) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-11-13T00:00:00Z (approve 2026-11-08)
- **Antrian:** SCHEDULED 2026-11-13T00:00:00Z
- **YouTube:** https://www.youtube.com/shorts/1U2YEYgAjyg

## Ep. 127 — `MW_LAVA_POTHOLES_3D_S136`

- **Judul YouTube:** Sports Car vs Giant Lava Potholes! Can Zippy Make It? 🌋🔥 NEW 3D Graphics | Ep. 127 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S05/E127_2026-11-09_lava_potholes/MW_LAVA_POTHOLES_3D_S136.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S05/E127_2026-11-09_lava_potholes/MW_LAVA_POTHOLES_3D_S136.json` · audit: `renders/megawheel_arena/S05/E127_2026-11-09_lava_potholes/MW_LAVA_POTHOLES_3D_S136_audit.md`
- **Season / seri / seed:** S05 / lava_potholes / 136
- **Tema / narator:** noon-clear-volcano / 
- **Durasi:** 49.67 s
- **Tokoh dan hasil:** Level 1: Zippy (sports) → rollback@obs0; Level 2: Hydro (firetruck) → stuck@obs1; Level 3 (juara): Sprinkles (icecream) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-11T16:00:00Z (approve 2026-11-09)
- **Antrian:** SCHEDULED 2026-11-11T16:00:00Z
- **YouTube:** https://www.youtube.com/shorts/JCOH6N2Jv_o

## Ep. 128 — `MW_SPLASH_3D_S161`

- **Judul YouTube:** Will Siren the Police Car Survive Slippery Splash Zone? 💦🚗 NEW 3D Graphics | Ep. 128 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S05/E128_2026-11-09_splash/MW_SPLASH_3D_S161.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S05/E128_2026-11-09_splash/MW_SPLASH_3D_S161.json` · audit: `renders/megawheel_arena/S05/E128_2026-11-09_splash/MW_SPLASH_3D_S161_audit.md`
- **Season / seri / seed:** S05 / splash / 161
- **Tema / narator:** sunset-clear-city / 
- **Durasi:** 49.6 s
- **Tokoh dan hasil:** Level 1: Siren (police) → crash@obs0; Level 2: Titan (bigrig) → stuck@obs1; Level 3 (juara): Grizzly (monster2) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-12T16:00:00Z (approve 2026-11-09)
- **Antrian:** SCHEDULED 2026-11-12T16:00:00Z
- **YouTube:** https://www.youtube.com/shorts/zQnxW07Cbak

## Ep. 129 — `MW_POTHOLES_3D_S849`

- **Judul YouTube:** Can Nitro Survive Giant Potholes? 🚗💥 NEW 3D Graphics | Ep. 129 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S05/E129_2026-11-10_potholes/MW_POTHOLES_3D_S849.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S05/E129_2026-11-10_potholes/MW_POTHOLES_3D_S849.json` · audit: `renders/megawheel_arena/S05/E129_2026-11-10_potholes/MW_POTHOLES_3D_S849_audit.md`
- **Season / seri / seed:** S05 / potholes / 849
- **Tema / narator:** sunset-clear-desert / 
- **Durasi:** 49.27 s
- **Tokoh dan hasil:** Level 1: Nitro (f1) → pit@obs0; Level 2: Hydro (firetruck) → rollback@obs1; Level 3 (juara): Titan (bigrig) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-13T16:00:00Z (approve 2026-11-10)
- **Antrian:** SCHEDULED 2026-11-13T16:00:00Z
- **YouTube:** https://www.youtube.com/shorts/7xGYkU1uEGc

## Ep. 130 — `MW_BUMPS_3D_S164`

- **Judul YouTube:** Will Siren the Police Car Survive Giant Speed Bumps? 🚗💥 NEW 3D Graphics | Ep. 130 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S05/E130_2026-11-09_bumps/MW_BUMPS_3D_S164.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S05/E130_2026-11-09_bumps/MW_BUMPS_3D_S164.json` · audit: `renders/megawheel_arena/S05/E130_2026-11-09_bumps/MW_BUMPS_3D_S164_audit.md`
- **Season / seri / seed:** S05 / bumps / 164
- **Tema / narator:** noon-clear-beach / 
- **Durasi:** 50.33 s
- **Tokoh dan hasil:** Level 1: Siren (police) → flip@obs0; Level 2: Buster (bus) → stuck@obs1; Level 3 (juara): Rocky (monster) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-14T16:00:00Z (approve 2026-11-09)
- **Antrian:** SCHEDULED 2026-11-14T16:00:00Z
- **YouTube:** https://www.youtube.com/shorts/YtwS4YoMwZs

## Ep. 131 — `MW_LAVA_3D_S162`

- **Judul YouTube:** Can Nitro the Race Car Survive Erupting Lava Road? 🌋🔥 NEW 3D Graphics | Ep. 131 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S05/E131_2026-11-09_lava/MW_LAVA_3D_S162.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S05/E131_2026-11-09_lava/MW_LAVA_3D_S162.json` · audit: `renders/megawheel_arena/S05/E131_2026-11-09_lava/MW_LAVA_3D_S162_audit.md`
- **Season / seri / seed:** S05 / lava / 162
- **Tema / narator:** sunset-clear-volcano / 
- **Durasi:** 49.9 s
- **Tokoh dan hasil:** Level 1: Nitro (f1) → pit@obs0; Level 2: Sprinkles (icecream) → stuck@obs1; Level 3 (juara): Hydro (firetruck) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-15T16:00:00Z (approve 2026-11-09)
- **Antrian:** SCHEDULED 2026-11-15T16:00:00Z
- **YouTube:** https://www.youtube.com/shorts/laCB4xlIu-M

## Ep. 132 — `MW_SMASH_3D_S194`

- **Judul YouTube:** Hydro, Rocky, Siren or Zippy? Last Car Standing! 💥 NEW 3D Graphics | Ep. 132 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S05/E132_2026-11-09_smash25d/MW_SMASH_3D_S194.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S05/E132_2026-11-09_smash25d/MW_SMASH_3D_S194.json` · audit: `renders/megawheel_arena/S05/E132_2026-11-09_smash25d/MW_SMASH_3D_S194_audit.md`
- **Season / seri / seed:** S05 / smash25d / 194
- **Tema / narator:** sunset-rain-mountains / 
- **Durasi:** 57.9 s
- **Tokoh dan hasil:** Level 1: Hydro (firetruck) → p4+wreck; Level 2: Rocky (monster) → p3+wreck; Level 3 (juara): Siren (police) → p2+wreck; Level 4: Zippy (sports) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-14T00:00:00Z (approve 2026-11-09)
- **Antrian:** SCHEDULED 2026-11-14T00:00:00Z
- **YouTube:** https://www.youtube.com/shorts/KpP109__t9Q

## Ep. 133 — `MW_SMASH_3D_S256`

- **Judul YouTube:** Buster, Rocky, Nitro or Tilly? Last Car Standing! 💥 NEW 3D Graphics | Ep. 133 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S05/E133_2026-11-09_smash25d/MW_SMASH_3D_S256.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S05/E133_2026-11-09_smash25d/MW_SMASH_3D_S256.json` · audit: `renders/megawheel_arena/S05/E133_2026-11-09_smash25d/MW_SMASH_3D_S256_audit.md`
- **Season / seri / seed:** S05 / smash25d / 256
- **Tema / narator:** sunset-clear-beach / 
- **Durasi:** 57.57 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → p4+wreck; Level 2: Rocky (monster) → p3+wreck; Level 3 (juara): Nitro (f1) → p2+wreck; Level 4: Tilly (taxi) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-15T00:00:00Z (approve 2026-11-09)
- **Antrian:** SCHEDULED 2026-11-15T00:00:00Z
- **YouTube:** https://www.youtube.com/shorts/ng9Fic1XM5Q

## Ep. 134 — `MW_SMASH_3D_S193`

- **Judul YouTube:** Buster, Grizzly, Siren or Zippy? Last Car Standing! 💥 NEW 3D Graphics | Ep. 134 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S05/E134_2026-11-09_smash25d/MW_SMASH_3D_S193.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S05/E134_2026-11-09_smash25d/MW_SMASH_3D_S193.json` · audit: `renders/megawheel_arena/S05/E134_2026-11-09_smash25d/MW_SMASH_3D_S193_audit.md`
- **Season / seri / seed:** S05 / smash25d / 193
- **Tema / narator:** noon-clear-city / 
- **Durasi:** 53.07 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → win; Level 2: Grizzly (monster2) → p4+wreck; Level 3 (juara): Siren (police) → p3+wreck; Level 4: Zippy (sports) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-11-16T00:00:00Z (approve 2026-11-09)
- **Antrian:** SCHEDULED 2026-11-16T00:00:00Z
- **YouTube:** https://www.youtube.com/shorts/M6kk-Tp_JTM

## Ep. 135 — `MW_SMASH_3D_S187`

- **Judul YouTube:** Titan, Grizzly, Nitro or Siren? Last Car Standing! 💥 NEW 3D Graphics | Ep. 135 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S05/E135_2026-11-09_smash25d/MW_SMASH_3D_S187.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S05/E135_2026-11-09_smash25d/MW_SMASH_3D_S187.json` · audit: `renders/megawheel_arena/S05/E135_2026-11-09_smash25d/MW_SMASH_3D_S187_audit.md`
- **Season / seri / seed:** S05 / smash25d / 187
- **Tema / narator:** sunset-clear-countryside / 
- **Durasi:** 57.21 s
- **Tokoh dan hasil:** Level 1: Titan (bigrig) → win; Level 2: Grizzly (monster2) → p4+wreck; Level 3 (juara): Nitro (f1) → p3+wreck; Level 4: Siren (police) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-11-17T00:00:00Z (approve 2026-11-09)
- **Antrian:** SCHEDULED 2026-11-17T00:00:00Z
- **YouTube:** https://www.youtube.com/shorts/90Go5Eq3mOw

## Ep. 136 — `MW_RACE_3D_S640`

- **Judul YouTube:** Can Titan Survive the UFO? 🏁 NEW 3D Graphics | Ep. 136 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S05/E136_2026-11-09_race25d/MW_RACE_3D_S640.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S05/E136_2026-11-09_race25d/MW_RACE_3D_S640.json` · audit: `renders/megawheel_arena/S05/E136_2026-11-09_race25d/MW_RACE_3D_S640_audit.md`
- **Season / seri / seed:** S05 / race25d / 640
- **Tema / narator:** noon-clear-mountains / 
- **Durasi:** 34.1 s
- **Tokoh dan hasil:** Level 1: Titan (bigrig) → p4+ufo; Level 2: Grizzly (monster2) → p2; Level 3 (juara): Nitro (f1) → p3+wall+dodge; Level 4: Tilly (taxi) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-12T20:00:00Z (approve 2026-11-09)
- **Antrian:** SCHEDULED 2026-11-12T20:00:00Z
- **YouTube:** https://www.youtube.com/shorts/J4qistPtNXw

## Ep. 137 — `MW_RACE_3D_S743`

- **Judul YouTube:** Can Rocky Survive the Ice Dragon? 🏁 NEW 3D Graphics | Ep. 137 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S05/E137_2026-11-09_race25d/MW_RACE_3D_S743.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S05/E137_2026-11-09_race25d/MW_RACE_3D_S743.json` · audit: `renders/megawheel_arena/S05/E137_2026-11-09_race25d/MW_RACE_3D_S743_audit.md`
- **Season / seri / seed:** S05 / race25d / 743
- **Tema / narator:** morning-rain-countryside / 
- **Durasi:** 32.6 s
- **Tokoh dan hasil:** Level 1: Sprinkles (icecream) → p2; Level 2: Rocky (monster) → p4+dragon_ice; Level 3 (juara): Tilly (taxi) → p3+laser+dodge; Level 4: Zippy (sports) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-13T20:00:00Z (approve 2026-11-09)
- **Antrian:** SCHEDULED 2026-11-13T20:00:00Z
- **YouTube:** https://www.youtube.com/shorts/0sTqfnXpmCE

## Ep. 138 — `MW_RACE_3D_S1153`

- **Judul YouTube:** Nitro Meets the Giant Hammer! Who Wins the Race? 🏁 NEW 3D Graphics | Ep. 138 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S05/E138_2026-11-09_race25d/MW_RACE_3D_S1153.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S05/E138_2026-11-09_race25d/MW_RACE_3D_S1153.json` · audit: `renders/megawheel_arena/S05/E138_2026-11-09_race25d/MW_RACE_3D_S1153_audit.md`
- **Season / seri / seed:** S05 / race25d / 1153
- **Tema / narator:** night-clear-city / 
- **Durasi:** 32.53 s
- **Tokoh dan hasil:** Level 1: Sprinkles (icecream) → win; Level 2: Rocky (monster) → p2+dodge; Level 3 (juara): Nitro (f1) → p4+hammer; Level 4: Tilly (taxi) → p3+puddle
- **Status:** UPLOADED_SCHEDULED 2026-11-14T20:00:00Z (approve 2026-11-09)
- **Antrian:** SCHEDULED 2026-11-14T20:00:00Z
- **YouTube:** https://www.youtube.com/shorts/OSrDOW8KXY8

## Ep. 139 — `MW_RACE_3D_S536`

- **Judul YouTube:** Can Tilly Survive the Oil Slick? 🏁 NEW 3D Graphics | Ep. 139 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S05/E139_2026-11-09_race25d/MW_RACE_3D_S536.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S05/E139_2026-11-09_race25d/MW_RACE_3D_S536.json` · audit: `renders/megawheel_arena/S05/E139_2026-11-09_race25d/MW_RACE_3D_S536_audit.md`
- **Season / seri / seed:** S05 / race25d / 536
- **Tema / narator:** morning-clear-desert / 
- **Durasi:** 34.83 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → p2; Level 2: Grizzly (monster2) → win; Level 3 (juara): Tilly (taxi) → p3+oil; Level 4: Zippy (sports) → p4+crusher+dodge
- **Status:** UPLOADED_SCHEDULED 2026-11-15T20:00:00Z (approve 2026-11-09)
- **Antrian:** SCHEDULED 2026-11-15T20:00:00Z
- **YouTube:** https://www.youtube.com/shorts/_rbjJiRv478

## Ep. 140 — `MW_RACE_3D_S539`

- **Judul YouTube:** Can Zippy Survive the Ice Dragon? 🏁 NEW 3D Graphics | Ep. 140 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S05/E140_2026-11-09_race25d/MW_RACE_3D_S539.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S05/E140_2026-11-09_race25d/MW_RACE_3D_S539.json` · audit: `renders/megawheel_arena/S05/E140_2026-11-09_race25d/MW_RACE_3D_S539_audit.md`
- **Season / seri / seed:** S05 / race25d / 539
- **Tema / narator:** night-clear-beach / 
- **Durasi:** 33.51 s
- **Tokoh dan hasil:** Level 1: Sprinkles (icecream) → p2; Level 2: Rocky (monster) → win; Level 3 (juara): Nitro (f1) → p4+ufo+dodge; Level 4: Zippy (sports) → p3+dragon_ice
- **Status:** UPLOADED_SCHEDULED 2026-11-16T20:00:00Z (approve 2026-11-09)
- **Antrian:** SCHEDULED 2026-11-16T20:00:00Z
- **YouTube:** https://www.youtube.com/shorts/k31g03Xaq08

## Ep. 141 — `MW_RACE_3D_S766`

- **Judul YouTube:** Grizzly vs the Giant Hammer! Who Wins the Race? 🏁 NEW 3D Graphics | Ep. 141 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S05/E141_2026-11-10_race25d/MW_RACE_3D_S766.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S05/E141_2026-11-10_race25d/MW_RACE_3D_S766.json` · audit: `renders/megawheel_arena/S05/E141_2026-11-10_race25d/MW_RACE_3D_S766_audit.md`
- **Season / seri / seed:** S05 / race25d / 766
- **Tema / narator:** morning-clear-mountains / 
- **Durasi:** 33.21 s
- **Tokoh dan hasil:** Level 1: Hydro (firetruck) → p2+dodge; Level 2: Grizzly (monster2) → p4+hammer; Level 3 (juara): Siren (police) → win; Level 4: Tilly (taxi) → p3+wall
- **Status:** UPLOADED_SCHEDULED 2026-11-17T20:00:00Z (approve 2026-11-11)
- **Antrian:** SCHEDULED 2026-11-17T20:00:00Z
- **YouTube:** https://www.youtube.com/shorts/5j6JdaQ53Jo

## Ep. 142 — `MW_SMASH_3D_S292`

- **Judul YouTube:** Last Car Standing in the Lava Arena! 💥 NEW 3D Graphics | Ep. 142 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S05/E142_2026-11-10_smash25d/MW_SMASH_3D_S292.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S05/E142_2026-11-10_smash25d/MW_SMASH_3D_S292.json` · audit: `renders/megawheel_arena/S05/E142_2026-11-10_smash25d/MW_SMASH_3D_S292_audit.md`
- **Season / seri / seed:** S05 / smash25d / 292
- **Tema / narator:** night-clear-desert / 
- **Durasi:** 58.23 s
- **Tokoh dan hasil:** Level 1: Hydro (firetruck) → win; Level 2: Grizzly (monster2) → p4+wreck; Level 3 (juara): Tilly (taxi) → p3+wreck; Level 4: Zippy (sports) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-11-18T00:00:00Z (approve 2026-11-11)
- **Antrian:** SCHEDULED 2026-11-18T00:00:00Z
- **YouTube:** https://www.youtube.com/shorts/rQjKDfHSOkk

## Ep. 143 — `MW_SPLASH_3D_S2110`

- **Judul YouTube:** Race Car vs Slippery Splash Zone! Can Nitro Make It? 💦🚗 NEW 3D Graphics | Ep. 143 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S05/E143_2026-11-11_splash/MW_SPLASH_3D_S2110.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S05/E143_2026-11-11_splash/MW_SPLASH_3D_S2110.json` · audit: `renders/megawheel_arena/S05/E143_2026-11-11_splash/MW_SPLASH_3D_S2110_audit.md`
- **Season / seri / seed:** S05 / splash / 2110
- **Tema / narator:** sunset-clear-city / 
- **Durasi:** 56.9 s
- **Tokoh dan hasil:** Level 1: Nitro (f1) → flip@obs0; Level 2: Buster (bus) → crash@obs1; Level 3 (juara): Sprinkles (icecream) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-17T16:00:00Z (approve 2026-11-11)
- **Antrian:** SCHEDULED 2026-11-17T16:00:00Z
- **YouTube:** https://www.youtube.com/shorts/3Ngl7BZMMog

## Ep. 144 — `MW_RACE_3D_S761`

- **Judul YouTube:** Falling Containers Ahead! Can Siren Still Win? 🏁 NEW 3D Graphics | Ep. 144 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S05/E144_2026-11-10_race25d/MW_RACE_3D_S761.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S05/E144_2026-11-10_race25d/MW_RACE_3D_S761.json` · audit: `renders/megawheel_arena/S05/E144_2026-11-10_race25d/MW_RACE_3D_S761_audit.md`
- **Season / seri / seed:** S05 / race25d / 761
- **Tema / narator:** noon-clear-countryside / 
- **Durasi:** 32.73 s
- **Tokoh dan hasil:** Level 1: Titan (bigrig) → p2+dodge; Level 2: Grizzly (monster2) → p4+ufo; Level 3 (juara): Siren (police) → p3+container; Level 4: Zippy (sports) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-18T20:00:00Z (approve 2026-11-11)
- **Antrian:** SCHEDULED 2026-11-18T20:00:00Z
- **YouTube:** https://www.youtube.com/shorts/m_GvJYYVf4A

## Ep. 145 — `MW_SMASH_3D_S335`

- **Judul YouTube:** Titan, Grizzly, Tilly or Siren? Last Car Standing! 💥 NEW 3D Graphics | Ep. 145 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S05/E145_2026-11-10_smash25d/MW_SMASH_3D_S335.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S05/E145_2026-11-10_smash25d/MW_SMASH_3D_S335.json` · audit: `renders/megawheel_arena/S05/E145_2026-11-10_smash25d/MW_SMASH_3D_S335_audit.md`
- **Season / seri / seed:** S05 / smash25d / 335
- **Tema / narator:** morning-clear-mountains / 
- **Durasi:** 56.11 s
- **Tokoh dan hasil:** Level 1: Titan (bigrig) → p4+wreck; Level 2: Grizzly (monster2) → p3+wreck; Level 3 (juara): Tilly (taxi) → p2+wreck; Level 4: Siren (police) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-19T00:00:00Z (approve 2026-11-11)
- **Antrian:** SCHEDULED 2026-11-19T00:00:00Z
- **YouTube:** https://www.youtube.com/shorts/6cc3xogGOn0

## Ep. 146 — `MW_BUMPS_3D_S2003`

- **Judul YouTube:** Will Tilly the Taxi Survive Giant Speed Bumps? 🚗💥 NEW 3D Graphics | Ep. 146 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S05/E146_2026-11-10_bumps/MW_BUMPS_3D_S2003.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S05/E146_2026-11-10_bumps/MW_BUMPS_3D_S2003.json` · audit: `renders/megawheel_arena/S05/E146_2026-11-10_bumps/MW_BUMPS_3D_S2003_audit.md`
- **Season / seri / seed:** S05 / bumps / 2003
- **Tema / narator:** night-clear-countryside / 
- **Durasi:** 51.6 s
- **Tokoh dan hasil:** Level 1: Tilly (taxi) → flip@obs0; Level 2: Hydro (firetruck) → flip@obs1; Level 3 (juara): Grizzly (monster2) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-18T16:00:00Z (approve 2026-11-11)
- **Antrian:** SCHEDULED 2026-11-18T16:00:00Z
- **YouTube:** https://www.youtube.com/shorts/h-zoOU3A3sM

## Ep. 147 — `MW_RACE_3D_S872`

- **Judul YouTube:** Can Grizzly Survive the Lava? 🏁 NEW 3D Graphics | Ep. 147 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S05/E147_2026-11-10_race25d/MW_RACE_3D_S872.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S05/E147_2026-11-10_race25d/MW_RACE_3D_S872.json` · audit: `renders/megawheel_arena/S05/E147_2026-11-10_race25d/MW_RACE_3D_S872_audit.md`
- **Season / seri / seed:** S05 / race25d / 872
- **Tema / narator:** noon-rain-mountains / 
- **Durasi:** 32.03 s
- **Tokoh dan hasil:** Level 1: Hydro (firetruck) → p4; Level 2: Grizzly (monster2) → p2+lava; Level 3 (juara): Siren (police) → p3+pothole+dodge; Level 4: Tilly (taxi) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-19T20:00:00Z (approve 2026-11-11)
- **Antrian:** SCHEDULED 2026-11-19T20:00:00Z
- **YouTube:** https://www.youtube.com/shorts/puwbkwcIFxY

## Ep. 148 — `MW_SMASH_3D_S293`

- **Judul YouTube:** Sprinkles, Rocky, Zippy or Tilly? Last Car Standing! 💥 NEW 3D Graphics | Ep. 148 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S05/E148_2026-11-10_smash25d/MW_SMASH_3D_S293.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S05/E148_2026-11-10_smash25d/MW_SMASH_3D_S293.json` · audit: `renders/megawheel_arena/S05/E148_2026-11-10_smash25d/MW_SMASH_3D_S293_audit.md`
- **Season / seri / seed:** S05 / smash25d / 293
- **Tema / narator:** morning-clear-countryside / 
- **Durasi:** 57.17 s
- **Tokoh dan hasil:** Level 1: Sprinkles (icecream) → p4+wreck; Level 2: Rocky (monster) → win; Level 3 (juara): Zippy (sports) → p3+wreck; Level 4: Tilly (taxi) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-11-20T00:00:00Z (approve 2026-11-11)
- **Antrian:** SCHEDULED 2026-11-20T00:00:00Z
- **YouTube:** https://www.youtube.com/shorts/y8zUwlsP1Rk

## Ep. 149 — `MW_SPLASH_3D_S2100`

- **Judul YouTube:** Can Zippy the Sports Car Survive Slippery Splash Zone? 💦🚗 NEW 3D Graphics | Ep. 149 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S05/E149_2026-11-11_splash/MW_SPLASH_3D_S2100.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S05/E149_2026-11-11_splash/MW_SPLASH_3D_S2100.json` · audit: `renders/megawheel_arena/S05/E149_2026-11-11_splash/MW_SPLASH_3D_S2100_audit.md`
- **Season / seri / seed:** S05 / splash / 2100
- **Tema / narator:** noon-rain-beach / 
- **Durasi:** 48.47 s
- **Tokoh dan hasil:** Level 1: Zippy (sports) → flip@obs0; Level 2: Buster (bus) → crash@obs1; Level 3 (juara): Titan (bigrig) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-19T16:00:00Z (approve 2026-11-11)
- **Antrian:** SCHEDULED 2026-11-19T16:00:00Z
- **YouTube:** https://www.youtube.com/shorts/8-MnXZGhuWY

## Ep. 150 — `MW_RACE_3D_S776`

- **Judul YouTube:** Siren Meets the Giant Hammer! Who Wins the Race? 🏁 NEW 3D Graphics | Ep. 150 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S05/E150_2026-11-10_race25d/MW_RACE_3D_S776.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S05/E150_2026-11-10_race25d/MW_RACE_3D_S776.json` · audit: `renders/megawheel_arena/S05/E150_2026-11-10_race25d/MW_RACE_3D_S776_audit.md`
- **Season / seri / seed:** S05 / race25d / 776
- **Tema / narator:** night-snow-countryside / 
- **Durasi:** 33.83 s
- **Tokoh dan hasil:** Level 1: Titan (bigrig) → p2; Level 2: Grizzly (monster2) → win; Level 3 (juara): Zippy (sports) → p3+container+dodge; Level 4: Siren (police) → p4+hammer
- **Status:** UPLOADED_SCHEDULED 2026-11-20T20:00:00Z (approve 2026-11-11)
- **Antrian:** SCHEDULED 2026-11-20T20:00:00Z
- **YouTube:** https://www.youtube.com/shorts/cs67P2RSRl4

## Ep. 151 — `MW_SMASH_3D_S407`

- **Judul YouTube:** Titan, Grizzly, Zippy or Nitro? Last Car Standing! 💥 NEW 3D Graphics | Ep. 151 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S06/E151_2026-11-10_smash25d/MW_SMASH_3D_S407.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S06/E151_2026-11-10_smash25d/MW_SMASH_3D_S407.json` · audit: `renders/megawheel_arena/S06/E151_2026-11-10_smash25d/MW_SMASH_3D_S407_audit.md`
- **Season / seri / seed:** S06 / smash25d / 407
- **Tema / narator:** night-clear-mountains / 
- **Durasi:** 58.01 s
- **Tokoh dan hasil:** Level 1: Titan (bigrig) → p4+wreck; Level 2: Grizzly (monster2) → p3+wreck; Level 3 (juara): Zippy (sports) → p2+wreck; Level 4: Nitro (f1) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-21T00:00:00Z (approve 2026-11-11)
- **Antrian:** SCHEDULED 2026-11-21T00:00:00Z
- **YouTube:** https://www.youtube.com/shorts/oKO-fIaFP3k

## Ep. 152 — `MW_BUMPS_3D_S2101`

- **Judul YouTube:** Race Car vs Giant Speed Bumps! Can Nitro Make It? 🚗💥 NEW 3D Graphics | Ep. 152 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S06/E152_2026-11-11_bumps/MW_BUMPS_3D_S2101.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S06/E152_2026-11-11_bumps/MW_BUMPS_3D_S2101.json` · audit: `renders/megawheel_arena/S06/E152_2026-11-11_bumps/MW_BUMPS_3D_S2101_audit.md`
- **Season / seri / seed:** S06 / bumps / 2101
- **Tema / narator:** sunset-snow-city / 
- **Durasi:** 52.63 s
- **Tokoh dan hasil:** Level 1: Nitro (f1) → flip@obs0; Level 2: Buster (bus) → stuck@obs1; Level 3 (juara): Rocky (monster) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-20T16:00:00Z (approve 2026-11-11)
- **Antrian:** SCHEDULED 2026-11-20T16:00:00Z
- **YouTube:** https://www.youtube.com/shorts/5WLEFngv9wU

## Ep. 153 — `MW_RACE_3D_S816`

- **Judul YouTube:** Will Tilly Make It Past Falling Containers? 🏁 NEW 3D Graphics | Ep. 153 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S06/E153_2026-11-11_race25d/MW_RACE_3D_S816.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S06/E153_2026-11-11_race25d/MW_RACE_3D_S816.json` · audit: `renders/megawheel_arena/S06/E153_2026-11-11_race25d/MW_RACE_3D_S816_audit.md`
- **Season / seri / seed:** S06 / race25d / 816
- **Tema / narator:** morning-rain-mountains / 
- **Durasi:** 32.77 s
- **Tokoh dan hasil:** Level 1: Titan (bigrig) → p2; Level 2: Rocky (monster) → win; Level 3 (juara): Zippy (sports) → p3+dragon_fire; Level 4: Tilly (taxi) → p4+container+dodge
- **Status:** UPLOADED_SCHEDULED 2026-11-21T20:00:00Z (approve 2026-11-11)
- **Antrian:** SCHEDULED 2026-11-21T20:00:00Z
- **YouTube:** https://www.youtube.com/shorts/Z0pONNH4gOI

## Ep. 154 — `MW_SMASH_3D_S298`

- **Judul YouTube:** Hydro, Grizzly, Siren or Tilly? Last Car Standing! 💥 NEW 3D Graphics | Ep. 154 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S06/E154_2026-11-10_smash25d/MW_SMASH_3D_S298.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S06/E154_2026-11-10_smash25d/MW_SMASH_3D_S298.json` · audit: `renders/megawheel_arena/S06/E154_2026-11-10_smash25d/MW_SMASH_3D_S298_audit.md`
- **Season / seri / seed:** S06 / smash25d / 298
- **Tema / narator:** noon-clear-desert / 
- **Durasi:** 56.2 s
- **Tokoh dan hasil:** Level 1: Hydro (firetruck) → p4+wreck; Level 2: Grizzly (monster2) → win; Level 3 (juara): Siren (police) → p3+wreck; Level 4: Tilly (taxi) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-11-22T00:00:00Z (approve 2026-11-11)
- **Antrian:** SCHEDULED 2026-11-22T00:00:00Z
- **YouTube:** https://www.youtube.com/shorts/74uYD8gkB-0

## Ep. 155 — `MW_SPLASH_3D_S2103`

- **Judul YouTube:** Can Nitro the Race Car Survive Slippery Splash Zone? 💦🚗 NEW 3D Graphics | Ep. 155 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S06/E155_2026-11-11_splash/MW_SPLASH_3D_S2103.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S06/E155_2026-11-11_splash/MW_SPLASH_3D_S2103.json` · audit: `renders/megawheel_arena/S06/E155_2026-11-11_splash/MW_SPLASH_3D_S2103_audit.md`
- **Season / seri / seed:** S06 / splash / 2103
- **Tema / narator:** sunset-clear-desert / 
- **Durasi:** 55.7 s
- **Tokoh dan hasil:** Level 1: Nitro (f1) → crash@obs0; Level 2: Sprinkles (icecream) → rollback@obs1; Level 3 (juara): Buster (bus) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-21T16:00:00Z (approve 2026-11-11)
- **Antrian:** SCHEDULED 2026-11-21T16:00:00Z
- **YouTube:** https://www.youtube.com/shorts/sKHKsb7C_SQ

## Ep. 156 — `MW_RACE_3D_S787`

- **Judul YouTube:** Can Rocky Survive the UFO? 🏁 NEW 3D Graphics | Ep. 156 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S06/E156_2026-11-11_race25d/MW_RACE_3D_S787.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S06/E156_2026-11-11_race25d/MW_RACE_3D_S787.json` · audit: `renders/megawheel_arena/S06/E156_2026-11-11_race25d/MW_RACE_3D_S787_audit.md`
- **Season / seri / seed:** S06 / race25d / 787
- **Tema / narator:** night-clear-desert / 
- **Durasi:** 33.3 s
- **Tokoh dan hasil:** Level 1: Hydro (firetruck) → p3+puddle; Level 2: Rocky (monster) → p4+ufo; Level 3 (juara): Siren (police) → p2+dodge; Level 4: Nitro (f1) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-22T20:00:00Z (approve 2026-11-11)
- **Antrian:** SCHEDULED 2026-11-22T20:00:00Z
- **YouTube:** https://www.youtube.com/shorts/0kW8KxLWHxs

## Ep. 157 — `MW_SMASH_3D_S342`

- **Judul YouTube:** Sprinkles, Rocky, Nitro or Siren? Last Car Standing! 💥 NEW 3D Graphics | Ep. 157 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S06/E157_2026-11-10_smash25d/MW_SMASH_3D_S342.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S06/E157_2026-11-10_smash25d/MW_SMASH_3D_S342.json` · audit: `renders/megawheel_arena/S06/E157_2026-11-10_smash25d/MW_SMASH_3D_S342_audit.md`
- **Season / seri / seed:** S06 / smash25d / 342
- **Tema / narator:** night-clear-beach / 
- **Durasi:** 57.87 s
- **Tokoh dan hasil:** Level 1: Sprinkles (icecream) → win; Level 2: Rocky (monster) → p4+wreck; Level 3 (juara): Nitro (f1) → p3+wreck; Level 4: Siren (police) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-11-23T00:00:00Z (approve 2026-11-11)
- **Antrian:** SCHEDULED 2026-11-23T00:00:00Z
- **YouTube:** https://www.youtube.com/shorts/YDpVqiqW5ug

## Ep. 158 — `MW_SPLASH_3D_S2000`

- **Judul YouTube:** Will Zippy the Sports Car Survive Slippery Splash Zone? 💦🚗 NEW 3D Graphics | Ep. 158 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S06/E158_2026-11-10_splash/MW_SPLASH_3D_S2000.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S06/E158_2026-11-10_splash/MW_SPLASH_3D_S2000.json` · audit: `renders/megawheel_arena/S06/E158_2026-11-10_splash/MW_SPLASH_3D_S2000_audit.md`
- **Season / seri / seed:** S06 / splash / 2000
- **Tema / narator:** night-clear-mountains / 
- **Durasi:** 52.1 s
- **Tokoh dan hasil:** Level 1: Zippy (sports) → flip@obs0; Level 2: Sprinkles (icecream) → rollback@obs1; Level 3 (juara): Hydro (firetruck) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-22T16:00:00Z (approve 2026-11-11)
- **Antrian:** SCHEDULED 2026-11-22T16:00:00Z
- **YouTube:** https://www.youtube.com/shorts/sn3DebpVswE

## Ep. 159 — `MW_RACE_3D_S817`

- **Judul YouTube:** Will Grizzly Make It Past the Giant Hammer? 🏁 NEW 3D Graphics | Ep. 159 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S06/E159_2026-11-11_race25d/MW_RACE_3D_S817.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S06/E159_2026-11-11_race25d/MW_RACE_3D_S817.json` · audit: `renders/megawheel_arena/S06/E159_2026-11-11_race25d/MW_RACE_3D_S817_audit.md`
- **Season / seri / seed:** S06 / race25d / 817
- **Tema / narator:** morning-clear-city / 
- **Durasi:** 34.13 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → p2; Level 2: Grizzly (monster2) → p4+hammer; Level 3 (juara): Tilly (taxi) → p3+dragon_fire+dodge; Level 4: Zippy (sports) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-23T20:00:00Z (approve 2026-11-11)
- **Antrian:** SCHEDULED 2026-11-23T20:00:00Z
- **YouTube:** https://www.youtube.com/shorts/Uj5eDxXamQc

## Ep. 160 — `MW_SMASH_3D_S396`

- **Judul YouTube:** Buster, Grizzly, Zippy or Tilly? Last Car Standing! 💥 NEW 3D Graphics | Ep. 160 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S06/E160_2026-11-10_smash25d/MW_SMASH_3D_S396.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S06/E160_2026-11-10_smash25d/MW_SMASH_3D_S396.json` · audit: `renders/megawheel_arena/S06/E160_2026-11-10_smash25d/MW_SMASH_3D_S396_audit.md`
- **Season / seri / seed:** S06 / smash25d / 396
- **Tema / narator:** morning-clear-city / 
- **Durasi:** 57.87 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → win; Level 2: Grizzly (monster2) → p4+wreck; Level 3 (juara): Zippy (sports) → p3+wreck; Level 4: Tilly (taxi) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-11-24T00:00:00Z (approve 2026-11-11)
- **Antrian:** SCHEDULED 2026-11-24T00:00:00Z
- **YouTube:** https://www.youtube.com/shorts/Oc8UgPw-yvA

## Ep. 161 — `MW_BUMPS_3D_S2111`

- **Judul YouTube:** Can Siren Survive Giant Speed Bumps? 🚗💥 NEW 3D Graphics | Ep. 161 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S06/E161_2026-11-12_bumps/MW_BUMPS_3D_S2111.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S06/E161_2026-11-12_bumps/MW_BUMPS_3D_S2111.json` · audit: `renders/megawheel_arena/S06/E161_2026-11-12_bumps/MW_BUMPS_3D_S2111_audit.md`
- **Season / seri / seed:** S06 / bumps / 2111
- **Tema / narator:** morning-clear-countryside / 
- **Durasi:** 48.13 s
- **Tokoh dan hasil:** Level 1: Siren (police) → flip@obs0; Level 2: Titan (bigrig) → stuck@obs1; Level 3 (juara): Grizzly (monster2) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-24T16:00:00Z (approve 2026-11-13)
- **Antrian:** SCHEDULED 2026-11-24T16:00:00Z
- **YouTube:** https://www.youtube.com/shorts/_m7fUkwtKeQ

## Ep. 162 — `MW_RACE_3D_S943`

- **Judul YouTube:** Nitro Meets Falling Containers! Who Wins the Race? 🏁 NEW 3D Graphics | Ep. 162 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S06/E162_2026-11-12_race25d/MW_RACE_3D_S943.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S06/E162_2026-11-12_race25d/MW_RACE_3D_S943.json` · audit: `renders/megawheel_arena/S06/E162_2026-11-12_race25d/MW_RACE_3D_S943_audit.md`
- **Season / seri / seed:** S06 / race25d / 943
- **Tema / narator:** sunset-clear-beach / 
- **Durasi:** 33.8 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → p4+dragon_ice; Level 2: Rocky (monster) → p2+dodge; Level 3 (juara): Nitro (f1) → p3+container; Level 4: Siren (police) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-24T20:00:00Z (approve 2026-11-13)
- **Antrian:** SCHEDULED 2026-11-24T20:00:00Z
- **YouTube:** https://www.youtube.com/shorts/lY9yL_99G4Q

## Ep. 163 — `MW_SMASH_3D_S422`

- **Judul YouTube:** Titan, Rocky, Nitro or Siren? Last Car Standing! 💥 NEW 3D Graphics | Ep. 163 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S06/E163_2026-11-12_smash25d/MW_SMASH_3D_S422.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S06/E163_2026-11-12_smash25d/MW_SMASH_3D_S422.json` · audit: `renders/megawheel_arena/S06/E163_2026-11-12_smash25d/MW_SMASH_3D_S422_audit.md`
- **Season / seri / seed:** S06 / smash25d / 422
- **Tema / narator:** noon-clear-beach / 
- **Durasi:** 53.1 s
- **Tokoh dan hasil:** Level 1: Titan (bigrig) → win; Level 2: Rocky (monster) → p4+wreck; Level 3 (juara): Nitro (f1) → p3+wreck; Level 4: Siren (police) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-11-25T00:00:00Z (approve 2026-11-13)
- **Antrian:** SCHEDULED 2026-11-25T00:00:00Z
- **YouTube:** https://www.youtube.com/shorts/gokPi-MgFUg

## Ep. 164 — `MW_SPLASH_3D_S2115`

- **Judul YouTube:** Can Siren Survive the Splash Zone? 🚗💥 NEW 3D Graphics | Ep. 164 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S06/E164_2026-11-12_splash/MW_SPLASH_3D_S2115.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S06/E164_2026-11-12_splash/MW_SPLASH_3D_S2115.json` · audit: `renders/megawheel_arena/S06/E164_2026-11-12_splash/MW_SPLASH_3D_S2115_audit.md`
- **Season / seri / seed:** S06 / splash / 2115
- **Tema / narator:** noon-rain-beach / 
- **Durasi:** 54.7 s
- **Tokoh dan hasil:** Level 1: Siren (police) → crash@obs0; Level 2: Titan (bigrig) → stuck@obs1; Level 3 (juara): Sprinkles (icecream) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-25T16:00:00Z (approve 2026-11-13)
- **Antrian:** SCHEDULED 2026-11-25T16:00:00Z
- **YouTube:** https://www.youtube.com/shorts/jNA3NCNx5GI

## Ep. 165 — `MW_RACE_3D_S925`

- **Judul YouTube:** Siren vs the Oil Slick! Who Wins the Race? 🏁 NEW 3D Graphics | Ep. 165 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S06/E165_2026-11-12_race25d/MW_RACE_3D_S925.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S06/E165_2026-11-12_race25d/MW_RACE_3D_S925.json` · audit: `renders/megawheel_arena/S06/E165_2026-11-12_race25d/MW_RACE_3D_S925_audit.md`
- **Season / seri / seed:** S06 / race25d / 925
- **Tema / narator:** noon-clear-countryside / 
- **Durasi:** 33.1 s
- **Tokoh dan hasil:** Level 1: Titan (bigrig) → p2+dodge; Level 2: Grizzly (monster2) → win; Level 3 (juara): Siren (police) → p3+oil; Level 4: Tilly (taxi) → p4+ufo
- **Status:** UPLOADED_SCHEDULED 2026-11-25T20:00:00Z (approve 2026-11-13)
- **Antrian:** SCHEDULED 2026-11-25T20:00:00Z
- **YouTube:** https://www.youtube.com/shorts/WV0WqGxQHb4

## Ep. 166 — `MW_SMASH_3D_S427`

- **Judul YouTube:** Last Car Standing in the Sea Arena! 💥 NEW 3D Graphics | Ep. 166 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S06/E166_2026-11-12_smash25d/MW_SMASH_3D_S427.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S06/E166_2026-11-12_smash25d/MW_SMASH_3D_S427.json` · audit: `renders/megawheel_arena/S06/E166_2026-11-12_smash25d/MW_SMASH_3D_S427_audit.md`
- **Season / seri / seed:** S06 / smash25d / 427
- **Tema / narator:** noon-snow-countryside / 
- **Durasi:** 55.8 s
- **Tokoh dan hasil:** Level 1: Sprinkles (icecream) → p4+wreck; Level 2: Rocky (monster) → p3+wreck; Level 3 (juara): Nitro (f1) → p2+wreck; Level 4: Siren (police) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-26T00:00:00Z (approve 2026-11-13)
- **Antrian:** SCHEDULED 2026-11-26T00:00:00Z
- **YouTube:** https://www.youtube.com/shorts/CU68r0HGT3U

## Ep. 167 — `MW_SPLASH_3D_S2124`

- **Judul YouTube:** Can Tilly the Taxi Survive Slippery Splash Zone? 💦🚗 NEW 3D Graphics | Ep. 167 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S06/E167_2026-11-12_splash/MW_SPLASH_3D_S2124.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S06/E167_2026-11-12_splash/MW_SPLASH_3D_S2124.json` · audit: `renders/megawheel_arena/S06/E167_2026-11-12_splash/MW_SPLASH_3D_S2124_audit.md`
- **Season / seri / seed:** S06 / splash / 2124
- **Tema / narator:** morning-clear-desert / 
- **Durasi:** 49.67 s
- **Tokoh dan hasil:** Level 1: Tilly (taxi) → flip@obs0; Level 2: Titan (bigrig) → stuck@obs1; Level 3 (juara): Siren (police) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-26T16:00:00Z (approve 2026-11-13)
- **Antrian:** SCHEDULED 2026-11-26T16:00:00Z
- **YouTube:** https://www.youtube.com/shorts/TSDOuSm4BZg

## Ep. 168 — `MW_RACE_3D_S974`

- **Judul YouTube:** The Giant Hammer Ahead! Can Siren Still Win? 🏁 NEW 3D Graphics | Ep. 168 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S06/E168_2026-11-12_race25d/MW_RACE_3D_S974.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S06/E168_2026-11-12_race25d/MW_RACE_3D_S974.json` · audit: `renders/megawheel_arena/S06/E168_2026-11-12_race25d/MW_RACE_3D_S974_audit.md`
- **Season / seri / seed:** S06 / race25d / 974
- **Tema / narator:** noon-clear-beach / 
- **Durasi:** 32.33 s
- **Tokoh dan hasil:** Level 1: Sprinkles (icecream) → p2; Level 2: Rocky (monster) → win; Level 3 (juara): Tilly (taxi) → p3+laser; Level 4: Siren (police) → p4+hammer+dodge
- **Status:** UPLOADED_SCHEDULED 2026-11-26T20:00:00Z (approve 2026-11-13)
- **Antrian:** SCHEDULED 2026-11-26T20:00:00Z
- **YouTube:** https://www.youtube.com/shorts/z7teVyXuRwM

## Ep. 169 — `MW_SMASH_3D_S433`

- **Judul YouTube:** Hydro, Rocky, Nitro or Tilly? Last Car Standing! 💥 NEW 3D Graphics | Ep. 169 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S06/E169_2026-11-12_smash25d/MW_SMASH_3D_S433.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S06/E169_2026-11-12_smash25d/MW_SMASH_3D_S433.json` · audit: `renders/megawheel_arena/S06/E169_2026-11-12_smash25d/MW_SMASH_3D_S433_audit.md`
- **Season / seri / seed:** S06 / smash25d / 433
- **Tema / narator:** morning-clear-desert / 
- **Durasi:** 54.77 s
- **Tokoh dan hasil:** Level 1: Hydro (firetruck) → p4+wreck; Level 2: Rocky (monster) → p3+wreck; Level 3 (juara): Nitro (f1) → p2+wreck; Level 4: Tilly (taxi) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-27T00:00:00Z (approve 2026-11-13)
- **Antrian:** SCHEDULED 2026-11-27T00:00:00Z
- **YouTube:** https://www.youtube.com/shorts/qLs84UbfVqs

## Ep. 170 — `MW_SPLASH_3D_S2160`

- **Judul YouTube:** Can Tilly Survive the Splash Zone? 🚗💥 NEW 3D Graphics | Ep. 170 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S06/E170_2026-11-12_splash/MW_SPLASH_3D_S2160.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S06/E170_2026-11-12_splash/MW_SPLASH_3D_S2160.json` · audit: `renders/megawheel_arena/S06/E170_2026-11-12_splash/MW_SPLASH_3D_S2160_audit.md`
- **Season / seri / seed:** S06 / splash / 2160
- **Tema / narator:** noon-rain-mountains / 
- **Durasi:** 47.63 s
- **Tokoh dan hasil:** Level 1: Tilly (taxi) → crash@obs0; Level 2: Titan (bigrig) → stuck@obs1; Level 3 (juara): Hydro (firetruck) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-27T16:00:00Z (approve 2026-11-13)
- **Antrian:** SCHEDULED 2026-11-27T16:00:00Z
- **YouTube:** https://www.youtube.com/shorts/7R0UVh3TPOU

## Ep. 171 — `MW_RACE_3D_S1023`

- **Judul YouTube:** Can Titan Survive the Ice Dragon? 🏁 NEW 3D Graphics | Ep. 171 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S06/E171_2026-11-12_race25d/MW_RACE_3D_S1023.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S06/E171_2026-11-12_race25d/MW_RACE_3D_S1023.json` · audit: `renders/megawheel_arena/S06/E171_2026-11-12_race25d/MW_RACE_3D_S1023_audit.md`
- **Season / seri / seed:** S06 / race25d / 1023
- **Tema / narator:** morning-clear-desert / 
- **Durasi:** 35.2 s
- **Tokoh dan hasil:** Level 1: Titan (bigrig) → p4+dragon_ice; Level 2: Grizzly (monster2) → p3+dodge; Level 3 (juara): Zippy (sports) → p2+laser; Level 4: Tilly (taxi) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-27T20:00:00Z (approve 2026-11-13)
- **Antrian:** SCHEDULED 2026-11-27T20:00:00Z
- **YouTube:** https://www.youtube.com/shorts/k8WrFtJXPBE

## Ep. 172 — `MW_SMASH_3D_S435`

- **Judul YouTube:** Last Car Standing in the Mud Arena! 💥 NEW 3D Graphics | Ep. 172 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S06/E172_2026-11-12_smash25d/MW_SMASH_3D_S435.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S06/E172_2026-11-12_smash25d/MW_SMASH_3D_S435.json` · audit: `renders/megawheel_arena/S06/E172_2026-11-12_smash25d/MW_SMASH_3D_S435_audit.md`
- **Season / seri / seed:** S06 / smash25d / 435
- **Tema / narator:** noon-rain-beach / 
- **Durasi:** 57.71 s
- **Tokoh dan hasil:** Level 1: Sprinkles (icecream) → p4+wreck; Level 2: Rocky (monster) → p3+wreck; Level 3 (juara): Nitro (f1) → win; Level 4: Siren (police) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-11-28T00:00:00Z (approve 2026-11-13)
- **Antrian:** SCHEDULED 2026-11-28T00:00:00Z
- **YouTube:** https://www.youtube.com/shorts/Ae0gYVD1FqE

## Ep. 173 — `MW_BUMPS_3D_S2112`

- **Judul YouTube:** Can Zippy Survive Giant Speed Bumps? 🚗💥 NEW 3D Graphics | Ep. 173 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S06/E173_2026-11-12_bumps/MW_BUMPS_3D_S2112.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S06/E173_2026-11-12_bumps/MW_BUMPS_3D_S2112.json` · audit: `renders/megawheel_arena/S06/E173_2026-11-12_bumps/MW_BUMPS_3D_S2112_audit.md`
- **Season / seri / seed:** S06 / bumps / 2112
- **Tema / narator:** morning-rain-beach / 
- **Durasi:** 50.27 s
- **Tokoh dan hasil:** Level 1: Zippy (sports) → flip@obs0; Level 2: Buster (bus) → stuck@obs1; Level 3 (juara): Grizzly (monster2) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-28T16:00:00Z (approve 2026-11-13)
- **Antrian:** SCHEDULED 2026-11-28T16:00:00Z
- **YouTube:** https://www.youtube.com/shorts/r70Ueo7SYq0

## Ep. 174 — `MW_RACE_3D_S929`

- **Judul YouTube:** Will Siren Make It Past the Oil Slick? 🏁 NEW 3D Graphics | Ep. 174 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S06/E174_2026-11-12_race25d/MW_RACE_3D_S929.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S06/E174_2026-11-12_race25d/MW_RACE_3D_S929.json` · audit: `renders/megawheel_arena/S06/E174_2026-11-12_race25d/MW_RACE_3D_S929_audit.md`
- **Season / seri / seed:** S06 / race25d / 929
- **Tema / narator:** sunset-clear-mountains / 
- **Durasi:** 32.2 s
- **Tokoh dan hasil:** Level 1: Sprinkles (icecream) → p2; Level 2: Rocky (monster) → p4+ufo; Level 3 (juara): Nitro (f1) → win; Level 4: Siren (police) → p3+oil+dodge
- **Status:** UPLOADED_SCHEDULED 2026-11-28T20:00:00Z (approve 2026-11-13)
- **Antrian:** SCHEDULED 2026-11-28T20:00:00Z
- **YouTube:** https://www.youtube.com/shorts/ZAnH4Hsi_5s

## Ep. 175 — `MW_SMASH_3D_S556`

- **Judul YouTube:** Titan, Rocky, Zippy or Nitro? Last Car Standing! 💥 NEW 3D Graphics | Ep. 175 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S06/E175_2026-11-12_smash25d/MW_SMASH_3D_S556.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S06/E175_2026-11-12_smash25d/MW_SMASH_3D_S556.json` · audit: `renders/megawheel_arena/S06/E175_2026-11-12_smash25d/MW_SMASH_3D_S556_audit.md`
- **Season / seri / seed:** S06 / smash25d / 556
- **Tema / narator:** sunset-clear-city / 
- **Durasi:** 57.33 s
- **Tokoh dan hasil:** Level 1: Titan (bigrig) → p4+wreck; Level 2: Rocky (monster) → p3+wreck; Level 3 (juara): Zippy (sports) → win; Level 4: Nitro (f1) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-11-29T00:00:00Z (approve 2026-11-13)
- **Antrian:** SCHEDULED 2026-11-29T00:00:00Z
- **YouTube:** https://www.youtube.com/shorts/nZtJx56cDKI

## Ep. 176 — `MW_SPLASH_3D_S2117`

- **Judul YouTube:** Siren vs the Splash Zone! Who Makes It? 🚗💥 NEW 3D Graphics | Ep. 176 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S06/E176_2026-11-12_splash/MW_SPLASH_3D_S2117.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S06/E176_2026-11-12_splash/MW_SPLASH_3D_S2117.json` · audit: `renders/megawheel_arena/S06/E176_2026-11-12_splash/MW_SPLASH_3D_S2117_audit.md`
- **Season / seri / seed:** S06 / splash / 2117
- **Tema / narator:** morning-clear-countryside / 
- **Durasi:** 55.27 s
- **Tokoh dan hasil:** Level 1: Siren (police) → flip@obs0; Level 2: Sprinkles (icecream) → flip@obs1; Level 3 (juara): Buster (bus) → win
- **Status:** UPLOADED_SCHEDULED 2026-11-29T16:00:00Z (approve 2026-11-13)
- **Antrian:** SCHEDULED 2026-11-29T16:00:00Z
- **YouTube:** https://www.youtube.com/shorts/yfq9VtiDAE4

## Ep. 177 — `MW_RACE_3D_S965`

- **Judul YouTube:** Will Rocky Make It Past Falling Containers? 🏁 NEW 3D Graphics | Ep. 177 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S06/E177_2026-11-12_race25d/MW_RACE_3D_S965.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S06/E177_2026-11-12_race25d/MW_RACE_3D_S965.json` · audit: `renders/megawheel_arena/S06/E177_2026-11-12_race25d/MW_RACE_3D_S965_audit.md`
- **Season / seri / seed:** S06 / race25d / 965
- **Tema / narator:** noon-rain-city / 
- **Durasi:** 34.87 s
- **Tokoh dan hasil:** Level 1: Titan (bigrig) → p3+dodge; Level 2: Rocky (monster) → p4+container; Level 3 (juara): Zippy (sports) → win; Level 4: Siren (police) → p2+ramp
- **Status:** UPLOADED_SCHEDULED 2026-11-29T20:00:00Z (approve 2026-11-13)
- **Antrian:** SCHEDULED 2026-11-29T20:00:00Z
- **YouTube:** https://www.youtube.com/shorts/V4x235mecdQ

## Ep. 178 — `MW_SMASH_3D_S425`

- **Judul YouTube:** Buster, Rocky, Nitro or Zippy? Last Car Standing! 💥 NEW 3D Graphics | Ep. 178 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S06/E178_2026-11-12_smash25d/MW_SMASH_3D_S425.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S06/E178_2026-11-12_smash25d/MW_SMASH_3D_S425.json` · audit: `renders/megawheel_arena/S06/E178_2026-11-12_smash25d/MW_SMASH_3D_S425_audit.md`
- **Season / seri / seed:** S06 / smash25d / 425
- **Tema / narator:** night-clear-desert / 
- **Durasi:** 54.87 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → p4+wreck; Level 2: Rocky (monster) → win; Level 3 (juara): Nitro (f1) → p3+wreck; Level 4: Zippy (sports) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-11-30T00:00:00Z (approve 2026-11-13)
- **Antrian:** SCHEDULED 2026-11-30T00:00:00Z
- **YouTube:** https://www.youtube.com/shorts/1g5gBfPPbMc

## Ep. 179 — `MW_RACE_3D_S1009`

- **Judul YouTube:** Can Zippy Survive the Giant Hammer? 🏁 NEW 3D Graphics | Ep. 179 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S06/E179_2026-11-12_race25d/MW_RACE_3D_S1009.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S06/E179_2026-11-12_race25d/MW_RACE_3D_S1009.json` · audit: `renders/megawheel_arena/S06/E179_2026-11-12_race25d/MW_RACE_3D_S1009_audit.md`
- **Season / seri / seed:** S06 / race25d / 1009
- **Tema / narator:** morning-rain-countryside / 
- **Durasi:** 36.53 s
- **Tokoh dan hasil:** Level 1: Titan (bigrig) → p2; Level 2: Grizzly (monster2) → win; Level 3 (juara): Tilly (taxi) → p4+dragon_fire; Level 4: Zippy (sports) → p3+hammer+dodge
- **Status:** UPLOADED_SCHEDULED 2026-11-30T20:00:00Z (approve 2026-11-13)
- **Antrian:** SCHEDULED 2026-11-30T20:00:00Z
- **YouTube:** https://www.youtube.com/shorts/P-Nphfrm9ug

## Ep. 180 — `MW_SMASH_3D_S436`

- **Judul YouTube:** Hydro, Rocky, Tilly or Siren? Last Car Standing! 💥 NEW 3D Graphics | Ep. 180 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S06/E180_2026-11-12_smash25d/MW_SMASH_3D_S436.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S06/E180_2026-11-12_smash25d/MW_SMASH_3D_S436.json` · audit: `renders/megawheel_arena/S06/E180_2026-11-12_smash25d/MW_SMASH_3D_S436_audit.md`
- **Season / seri / seed:** S06 / smash25d / 436
- **Tema / narator:** morning-clear-countryside / 
- **Durasi:** 58.13 s
- **Tokoh dan hasil:** Level 1: Hydro (firetruck) → win; Level 2: Rocky (monster) → p4+wreck; Level 3 (juara): Tilly (taxi) → p3+wreck; Level 4: Siren (police) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-12-01T00:00:00Z (approve 2026-11-13)
- **Antrian:** SCHEDULED 2026-12-01T00:00:00Z
- **YouTube:** https://www.youtube.com/shorts/ZKE023C4M4U

## Ep. 181 — `SIM_DUNGEON_V2_S039`

- **Judul YouTube:** Can Zippy the Sports Car Survive Deadly Dungeon Traps? 🪓🌋 NEW 3D Graphics | Ep. 181 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S07/E181_2026-11-16_dungeon/SIM_DUNGEON_V2_S039.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S07/E181_2026-11-16_dungeon/SIM_DUNGEON_V2_S039.json` · audit: `renders/megawheel_arena/S07/E181_2026-11-16_dungeon/SIM_DUNGEON_V2_S039_audit.md`
- **Season / seri / seed:** S07 / dungeon / 39
- **Tema / narator:** night-clear-volcano / chatterbox:m1
- **Durasi:** 50.8 s
- **Tokoh dan hasil:** Level 1: Zippy (sports) → smash@obs1+broken; Level 2: Hydro (firetruck) → rollback@obs2+broken; Level 3 (juara): Rocky (monster) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-07T16:00:00Z (approve 2026-11-25)
- **Antrian:** SCHEDULED 2026-12-07T16:00:00Z
- **YouTube:** https://www.youtube.com/shorts/zgUurddCSrw

## Ep. 182 — `MW_SMASH_3D_S5019_R7`

- **Judul YouTube:** Guest Star Siren Joins the Smash Arena! Who Survives? 💥 NEW 3D Graphics | Ep. 182 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S07/E182_2026-11-30_smash25d/MW_SMASH_3D_S5019_R7.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S07/E182_2026-11-30_smash25d/MW_SMASH_3D_S5019_R7.json` · audit: `renders/megawheel_arena/S07/E182_2026-11-30_smash25d/MW_SMASH_3D_S5019_R7_audit.md`
- **Season / seri / seed:** S07 / smash25d / 5019
- **Tema / narator:** night-clear-city / 
- **Durasi:** 34.9 s
- **Tokoh dan hasil:** Level 1: Hydro (firetruck) → win; Level 2: Grizzly (monster2) → p3+wreck; Level 3 (juara): Nitro (f1) → p4+wreck; Level 4: Siren (police) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-12-02T00:00:00Z (approve 2026-11-30)
- **Antrian:** SCHEDULED 2026-12-02T00:00:00Z
- **YouTube:** https://www.youtube.com/shorts/B3PvTz1H3Jc

## Ep. 183 — `MW_BUMPS_3D_S2219_R4`

- **Judul YouTube:** Will Nitro the Race Car Survive Giant Speed Bumps? 🚗💥 NEW 3D Graphics | Ep. 183 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S07/E183_2026-11-30_bumps/MW_BUMPS_3D_S2219_R4.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S07/E183_2026-11-30_bumps/MW_BUMPS_3D_S2219_R4.json` · audit: `renders/megawheel_arena/S07/E183_2026-11-30_bumps/MW_BUMPS_3D_S2219_R4_audit.md`
- **Season / seri / seed:** S07 / bumps / 2219
- **Tema / narator:** night-clear-mountains / 
- **Durasi:** 47.53 s
- **Tokoh dan hasil:** Level 1: Nitro (f1) → flip@obs0; Level 2: Hydro (firetruck) → stuck@obs1; Level 3 (juara): Grizzly (monster2) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-01T16:00:00Z (approve 2026-11-30)
- **Antrian:** SCHEDULED 2026-12-01T16:00:00Z
- **YouTube:** https://www.youtube.com/shorts/l_HIJFBogkg

## Ep. 184 — `MW_RACE_3D_S1414_R4`

- **Judul YouTube:** Can Siren Survive the Fire Dragon? 🏁 NEW 3D Graphics | Ep. 184 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S07/E184_2026-11-30_race25d/MW_RACE_3D_S1414_R4.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S07/E184_2026-11-30_race25d/MW_RACE_3D_S1414_R4.json` · audit: `renders/megawheel_arena/S07/E184_2026-11-30_race25d/MW_RACE_3D_S1414_R4_audit.md`
- **Season / seri / seed:** S07 / race25d / 1414
- **Tema / narator:** noon-rain-beach / 
- **Durasi:** 33.73 s
- **Tokoh dan hasil:** Level 1: Sprinkles (icecream) → p2+dodge; Level 2: Rocky (monster) → win; Level 3 (juara): Tilly (taxi) → p3+laser; Level 4: Siren (police) → p4+dragon_fire
- **Status:** UPLOADED_SCHEDULED 2026-12-01T20:00:00Z (approve 2026-11-30)
- **Antrian:** SCHEDULED 2026-12-01T20:00:00Z
- **YouTube:** https://www.youtube.com/shorts/RY6EndVfIFY

## Ep. 185 — `MW_SPLASH_3D_S2202_R4`

- **Judul YouTube:** Can Nitro Survive the Splash Zone? 🚗💥 NEW 3D Graphics | Ep. 185 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S07/E185_2026-11-30_splash/MW_SPLASH_3D_S2202_R4.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S07/E185_2026-11-30_splash/MW_SPLASH_3D_S2202_R4.json` · audit: `renders/megawheel_arena/S07/E185_2026-11-30_splash/MW_SPLASH_3D_S2202_R4_audit.md`
- **Season / seri / seed:** S07 / splash / 2202
- **Tema / narator:** sunset-clear-city / 
- **Durasi:** 58.33 s
- **Tokoh dan hasil:** Level 1: Nitro (f1) → flip@obs0; Level 2: Buster (bus) → crash@obs1; Level 3 (juara): Rocky (monster) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-02T16:00:00Z (approve 2026-11-30)
- **Antrian:** SCHEDULED 2026-12-02T16:00:00Z
- **YouTube:** https://www.youtube.com/shorts/uUcN0Dic-IQ

## Ep. 186 — `MW_RACE_3D_S1178_R3`

- **Judul YouTube:** Rocky vs Falling Containers! Who Wins the Race? 🏁 NEW 3D Graphics | Ep. 186 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S07/E186_2026-11-30_race25d/MW_RACE_3D_S1178_R3.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S07/E186_2026-11-30_race25d/MW_RACE_3D_S1178_R3.json` · audit: `renders/megawheel_arena/S07/E186_2026-11-30_race25d/MW_RACE_3D_S1178_R3_audit.md`
- **Season / seri / seed:** S07 / race25d / 1178
- **Tema / narator:** morning-clear-countryside / 
- **Durasi:** 33.6 s
- **Tokoh dan hasil:** Level 1: Sprinkles (icecream) → p3; Level 2: Rocky (monster) → p4+container; Level 3 (juara): Zippy (sports) → p2+meteor+dodge; Level 4: Tilly (taxi) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-02T20:00:00Z (approve 2026-11-30)
- **Antrian:** SCHEDULED 2026-12-02T20:00:00Z
- **YouTube:** https://www.youtube.com/shorts/5NSGHZq_v9k

## Ep. 187 — `MW_SMASH_3D_S715_R6`

- **Judul YouTube:** Race Champion Grizzly Crashes the Smash Arena! 💥 NEW 3D Graphics | Ep. 187 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S07/E187_2026-11-30_smash25d/MW_SMASH_3D_S715_R6.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S07/E187_2026-11-30_smash25d/MW_SMASH_3D_S715_R6.json` · audit: `renders/megawheel_arena/S07/E187_2026-11-30_smash25d/MW_SMASH_3D_S715_R6_audit.md`
- **Season / seri / seed:** S07 / smash25d / 715
- **Tema / narator:** sunset-snow-mountains / 
- **Durasi:** 35.97 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → win; Level 2: Zippy (sports) → p4+wreck; Level 3 (juara): Tilly (taxi) → p3+wreck; Level 4: Grizzly (monster2) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-12-03T00:00:00Z (approve 2026-11-30)
- **Antrian:** SCHEDULED 2026-12-03T00:00:00Z
- **YouTube:** https://www.youtube.com/shorts/NuxmaKrgJGs

## Ep. 188 — `MW_SPLASH_3D_S2203_R4`

- **Judul YouTube:** Sports Car vs Slippery Splash Zone! Can Zippy Make It? 💦🚗 NEW 3D Graphics | Ep. 188 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S07/E188_2026-11-30_splash/MW_SPLASH_3D_S2203_R4.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S07/E188_2026-11-30_splash/MW_SPLASH_3D_S2203_R4.json` · audit: `renders/megawheel_arena/S07/E188_2026-11-30_splash/MW_SPLASH_3D_S2203_R4_audit.md`
- **Season / seri / seed:** S07 / splash / 2203
- **Tema / narator:** sunset-clear-desert / 
- **Durasi:** 47.0 s
- **Tokoh dan hasil:** Level 1: Zippy (sports) → crash@obs0; Level 2: Buster (bus) → stuck@obs1; Level 3 (juara): Hydro (firetruck) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-03T16:00:00Z (approve 2026-11-30)
- **Antrian:** SCHEDULED 2026-12-03T16:00:00Z
- **YouTube:** https://www.youtube.com/shorts/o-S44w0Psh4

## Ep. 189 — `MW_RACE_3D_S1172_R3`

- **Judul YouTube:** Nitro vs the UFO! Who Wins the Race? 🏁 NEW 3D Graphics | Ep. 189 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S07/E189_2026-11-30_race25d/MW_RACE_3D_S1172_R3.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S07/E189_2026-11-30_race25d/MW_RACE_3D_S1172_R3.json` · audit: `renders/megawheel_arena/S07/E189_2026-11-30_race25d/MW_RACE_3D_S1172_R3_audit.md`
- **Season / seri / seed:** S07 / race25d / 1172
- **Tema / narator:** noon-clear-desert / 
- **Durasi:** 32.13 s
- **Tokoh dan hasil:** Level 1: Hydro (firetruck) → p2+dodge; Level 2: Grizzly (monster2) → p3+puddle; Level 3 (juara): Siren (police) → win; Level 4: Nitro (f1) → p4+ufo
- **Status:** UPLOADED_SCHEDULED 2026-12-03T20:00:00Z (approve 2026-11-30)
- **Antrian:** SCHEDULED 2026-12-03T20:00:00Z
- **YouTube:** https://www.youtube.com/shorts/gsXmrJZItng

## Ep. 190 — `MW_SMASH_3D_S955_R6`

- **Judul YouTube:** Race Champion Tilly Crashes the Smash Arena! 💥 NEW 3D Graphics | Ep. 190 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S07/E190_2026-11-30_smash25d/MW_SMASH_3D_S955_R6.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S07/E190_2026-11-30_smash25d/MW_SMASH_3D_S955_R6.json` · audit: `renders/megawheel_arena/S07/E190_2026-11-30_smash25d/MW_SMASH_3D_S955_R6_audit.md`
- **Season / seri / seed:** S07 / smash25d / 955
- **Tema / narator:** sunset-clear-desert / 
- **Durasi:** 35.53 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → p4+wreck; Level 2: Grizzly (monster2) → win; Level 3 (juara): Nitro (f1) → p3+wreck; Level 4: Tilly (taxi) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-12-04T00:00:00Z (approve 2026-11-30)
- **Antrian:** SCHEDULED 2026-12-04T00:00:00Z
- **YouTube:** https://www.youtube.com/shorts/9_PLzqxD2TU

## Ep. 191 — `MW_SPLASH_3D_S2206_R4`

- **Judul YouTube:** Nitro vs the Splash Zone! Who Makes It? 🚗💥 NEW 3D Graphics | Ep. 191 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S07/E191_2026-11-30_splash/MW_SPLASH_3D_S2206_R4.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S07/E191_2026-11-30_splash/MW_SPLASH_3D_S2206_R4.json` · audit: `renders/megawheel_arena/S07/E191_2026-11-30_splash/MW_SPLASH_3D_S2206_R4_audit.md`
- **Season / seri / seed:** S07 / splash / 2206
- **Tema / narator:** night-clear-mountains / 
- **Durasi:** 53.57 s
- **Tokoh dan hasil:** Level 1: Nitro (f1) → rollback@obs0; Level 2: Sprinkles (icecream) → rollback@obs1; Level 3 (juara): Titan (bigrig) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-04T16:00:00Z (approve 2026-11-30)
- **Antrian:** SCHEDULED 2026-12-04T16:00:00Z
- **YouTube:** https://www.youtube.com/shorts/AV5OTCzkyPY

## Ep. 192 — `MW_RACE_3D_S1323_R4`

- **Judul YouTube:** Can Sprinkles Survive the Fire Dragon? 🏁 NEW 3D Graphics | Ep. 192 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S07/E192_2026-11-30_race25d/MW_RACE_3D_S1323_R4.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S07/E192_2026-11-30_race25d/MW_RACE_3D_S1323_R4.json` · audit: `renders/megawheel_arena/S07/E192_2026-11-30_race25d/MW_RACE_3D_S1323_R4_audit.md`
- **Season / seri / seed:** S07 / race25d / 1323
- **Tema / narator:** morning-clear-mountains / 
- **Durasi:** 35.2 s
- **Tokoh dan hasil:** Level 1: Sprinkles (icecream) → p4+dragon_fire; Level 2: Rocky (monster) → p3+puddle; Level 3 (juara): Tilly (taxi) → p2+dodge; Level 4: Zippy (sports) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-04T20:00:00Z (approve 2026-11-30)
- **Antrian:** SCHEDULED 2026-12-04T20:00:00Z
- **YouTube:** https://www.youtube.com/shorts/8vp943JOMTs

## Ep. 193 — `MW_SMASH_3D_S947_R6`

- **Judul YouTube:** Race Champion Nitro Crashes the Smash Arena! 💥 NEW 3D Graphics | Ep. 193 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S07/E193_2026-11-30_smash25d/MW_SMASH_3D_S947_R6.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S07/E193_2026-11-30_smash25d/MW_SMASH_3D_S947_R6.json` · audit: `renders/megawheel_arena/S07/E193_2026-11-30_smash25d/MW_SMASH_3D_S947_R6_audit.md`
- **Season / seri / seed:** S07 / smash25d / 947
- **Tema / narator:** night-clear-mountains / 
- **Durasi:** 34.97 s
- **Tokoh dan hasil:** Level 1: Sprinkles (icecream) → win; Level 2: Rocky (monster) → p4+wreck; Level 3 (juara): Zippy (sports) → p3+wreck; Level 4: Nitro (f1) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-12-05T00:00:00Z (approve 2026-11-30)
- **Antrian:** SCHEDULED 2026-12-05T00:00:00Z
- **YouTube:** https://www.youtube.com/shorts/xZEx1AzJdCU

## Ep. 194 — `MW_BUMPS_3D_S2216_R4`

- **Judul YouTube:** Will Zippy the Sports Car Survive Giant Speed Bumps? 🚗💥 NEW 3D Graphics | Ep. 194 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S07/E194_2026-11-30_bumps/MW_BUMPS_3D_S2216_R4.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S07/E194_2026-11-30_bumps/MW_BUMPS_3D_S2216_R4.json` · audit: `renders/megawheel_arena/S07/E194_2026-11-30_bumps/MW_BUMPS_3D_S2216_R4_audit.md`
- **Season / seri / seed:** S07 / bumps / 2216
- **Tema / narator:** sunset-clear-city / 
- **Durasi:** 48.27 s
- **Tokoh dan hasil:** Level 1: Zippy (sports) → flip@obs0; Level 2: Hydro (firetruck) → stuck@obs1; Level 3 (juara): Grizzly (monster2) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-05T16:00:00Z (approve 2026-11-30)
- **Antrian:** SCHEDULED 2026-12-05T16:00:00Z
- **YouTube:** https://www.youtube.com/shorts/qA0sndEy-O4

## Ep. 195 — `MW_RACE_3D_S1157_R3`

- **Judul YouTube:** Titan vs Falling Containers! Who Wins the Race? 🏁 NEW 3D Graphics | Ep. 195 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S07/E195_2026-11-30_race25d/MW_RACE_3D_S1157_R3.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S07/E195_2026-11-30_race25d/MW_RACE_3D_S1157_R3.json` · audit: `renders/megawheel_arena/S07/E195_2026-11-30_race25d/MW_RACE_3D_S1157_R3_audit.md`
- **Season / seri / seed:** S07 / race25d / 1157
- **Tema / narator:** noon-clear-countryside / 
- **Durasi:** 31.23 s
- **Tokoh dan hasil:** Level 1: Titan (bigrig) → p4+container; Level 2: Grizzly (monster2) → p2+dodge; Level 3 (juara): Nitro (f1) → win; Level 4: Siren (police) → p3+dragon_ice
- **Status:** UPLOADED_SCHEDULED 2026-12-05T20:00:00Z (approve 2026-11-30)
- **Antrian:** SCHEDULED 2026-12-05T20:00:00Z
- **YouTube:** https://www.youtube.com/shorts/CJtcIS1c8oQ

## Ep. 196 — `MW_SMASH_3D_S1129_R6`

- **Judul YouTube:** Race Champion Hydro Crashes the Smash Arena! 💥 NEW 3D Graphics | Ep. 196 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S07/E196_2026-11-30_smash25d/MW_SMASH_3D_S1129_R6.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S07/E196_2026-11-30_smash25d/MW_SMASH_3D_S1129_R6.json` · audit: `renders/megawheel_arena/S07/E196_2026-11-30_smash25d/MW_SMASH_3D_S1129_R6_audit.md`
- **Season / seri / seed:** S07 / smash25d / 1129
- **Tema / narator:** sunset-clear-beach / 
- **Durasi:** 34.97 s
- **Tokoh dan hasil:** Level 1: Grizzly (monster2) → p4+wreck; Level 2: Zippy (sports) → win; Level 3 (juara): Nitro (f1) → p3+wreck; Level 4: Hydro (firetruck) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-12-06T00:00:00Z (approve 2026-11-30)
- **Antrian:** SCHEDULED 2026-12-06T00:00:00Z
- **YouTube:** https://www.youtube.com/shorts/Ia6rDYpLepE

## Ep. 197 — `MW_SPLASH_3D_S2205_R4`

- **Judul YouTube:** Tilly vs the Splash Zone! Who Makes It? 🚗💥 NEW 3D Graphics | Ep. 197 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S07/E197_2026-11-30_splash/MW_SPLASH_3D_S2205_R4.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S07/E197_2026-11-30_splash/MW_SPLASH_3D_S2205_R4.json` · audit: `renders/megawheel_arena/S07/E197_2026-11-30_splash/MW_SPLASH_3D_S2205_R4_audit.md`
- **Season / seri / seed:** S07 / splash / 2205
- **Tema / narator:** night-clear-desert / 
- **Durasi:** 55.5 s
- **Tokoh dan hasil:** Level 1: Tilly (taxi) → crash@obs0; Level 2: Buster (bus) → crash@obs1; Level 3 (juara): Rocky (monster) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-06T16:00:00Z (approve 2026-11-30)
- **Antrian:** SCHEDULED 2026-12-06T16:00:00Z
- **YouTube:** https://www.youtube.com/shorts/Daqd7QtTb8Q

## Ep. 198 — `MW_RACE_3D_S1451_R3`

- **Judul YouTube:** Tilly vs the Meteors! Who Wins the Race? 🏁 NEW 3D Graphics | Ep. 198 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S07/E198_2026-11-30_race25d/MW_RACE_3D_S1451_R3.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S07/E198_2026-11-30_race25d/MW_RACE_3D_S1451_R3.json` · audit: `renders/megawheel_arena/S07/E198_2026-11-30_race25d/MW_RACE_3D_S1451_R3_audit.md`
- **Season / seri / seed:** S07 / race25d / 1451
- **Tema / narator:** sunset-clear-beach / 
- **Durasi:** 38.03 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → p4+dodge; Level 2: Grizzly (monster2) → win; Level 3 (juara): Tilly (taxi) → p2+meteor; Level 4: Siren (police) → p3+pothole
- **Status:** UPLOADED_SCHEDULED 2026-12-06T20:00:00Z (approve 2026-11-30)
- **Antrian:** SCHEDULED 2026-12-06T20:00:00Z
- **YouTube:** https://www.youtube.com/shorts/fUnYS3-a0WA

## Ep. 199 — `MW_SMASH_3D_S654_R6`

- **Judul YouTube:** Race Champion Zippy Crashes the Smash Arena! 💥 NEW 3D Graphics | Ep. 199 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S07/E199_2026-11-30_smash25d/MW_SMASH_3D_S654_R6.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S07/E199_2026-11-30_smash25d/MW_SMASH_3D_S654_R6.json` · audit: `renders/megawheel_arena/S07/E199_2026-11-30_smash25d/MW_SMASH_3D_S654_R6_audit.md`
- **Season / seri / seed:** S07 / smash25d / 654
- **Tema / narator:** sunset-rain-city / 
- **Durasi:** 32.13 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → p4+wreck; Level 2: Grizzly (monster2) → p3+wreck; Level 3 (juara): Nitro (f1) → win; Level 4: Zippy (sports) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-12-07T00:00:00Z (approve 2026-11-30)
- **Antrian:** SCHEDULED 2026-12-07T00:00:00Z
- **YouTube:** https://www.youtube.com/shorts/dqCkAt67xA0

## Ep. 200 — `MW_RACE_3D_S1301_R3`

- **Judul YouTube:** Rocky vs the UFO! Who Wins the Race? 🏁 NEW 3D Graphics | Ep. 200 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S07/E200_2026-11-30_race25d/MW_RACE_3D_S1301_R3.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S07/E200_2026-11-30_race25d/MW_RACE_3D_S1301_R3.json` · audit: `renders/megawheel_arena/S07/E200_2026-11-30_race25d/MW_RACE_3D_S1301_R3_audit.md`
- **Season / seri / seed:** S07 / race25d / 1301
- **Tema / narator:** night-snow-city / 
- **Durasi:** 34.57 s
- **Tokoh dan hasil:** Level 1: Sprinkles (icecream) → p3+dodge; Level 2: Rocky (monster) → p4+ufo; Level 3 (juara): Tilly (taxi) → win; Level 4: Zippy (sports) → p2+pothole
- **Status:** UPLOADED_SCHEDULED 2026-12-07T20:00:00Z (approve 2026-11-30)
- **Antrian:** SCHEDULED 2026-12-07T20:00:00Z
- **YouTube:** https://www.youtube.com/shorts/oxhIwhV0rGY

## Ep. 201 — `MW_SMASH_3D_S662_R6`

- **Judul YouTube:** Race Champion Buster Crashes the Smash Arena! 💥 NEW 3D Graphics | Ep. 201 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S07/E201_2026-11-30_smash25d/MW_SMASH_3D_S662_R6.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S07/E201_2026-11-30_smash25d/MW_SMASH_3D_S662_R6.json` · audit: `renders/megawheel_arena/S07/E201_2026-11-30_smash25d/MW_SMASH_3D_S662_R6_audit.md`
- **Season / seri / seed:** S07 / smash25d / 662
- **Tema / narator:** night-clear-desert / 
- **Durasi:** 35.37 s
- **Tokoh dan hasil:** Level 1: Rocky (monster) → win; Level 2: Tilly (taxi) → p4+wreck; Level 3 (juara): Zippy (sports) → p3+wreck; Level 4: Buster (bus) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-12-08T00:00:00Z (approve 2026-11-30)
- **Antrian:** SCHEDULED 2026-12-08T00:00:00Z
- **YouTube:** https://www.youtube.com/shorts/UZg1D3A_YF4

## Ep. 202 — `MW_SMASH_3D_S5041_R5`

- **Judul YouTube:** Mystery Guest Dozer Crashes the Smash Arena! 💥 NEW 3D Graphics | Ep. 202 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S07/E202_2026-11-30_smash25d/MW_SMASH_3D_S5041_R5.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S07/E202_2026-11-30_smash25d/MW_SMASH_3D_S5041_R5.json` · audit: `renders/megawheel_arena/S07/E202_2026-11-30_smash25d/MW_SMASH_3D_S5041_R5_audit.md`
- **Season / seri / seed:** S07 / smash25d / 5041
- **Tema / narator:** noon-rain-beach / 
- **Durasi:** 35.0 s
- **Tokoh dan hasil:** Level 1: Rocky (monster) → p4+wreck; Level 2: Zippy (sports) → p3+wreck; Level 3 (juara): Siren (police) → p2+wreck; Level 4: dozer (dozer) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-09T00:00:00Z (approve 2026-11-30)
- **Antrian:** SCHEDULED 2026-12-09T00:00:00Z
- **YouTube:** https://www.youtube.com/shorts/mTzpxogFRmo

## Ep. 203 — `MW_PENDULUM_3D_S022`

- **Judul YouTube:** Taxi vs A Giant Swinging Wrecking Ball! Can Tilly Make It? 💥 NEW 3D Graphics | Ep. 203 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S07/E203_2026-12-05_pendulum/MW_PENDULUM_3D_S022.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S07/E203_2026-12-05_pendulum/MW_PENDULUM_3D_S022.json` · audit: `renders/megawheel_arena/S07/E203_2026-12-05_pendulum/MW_PENDULUM_3D_S022_audit.md`
- **Season / seri / seed:** S07 / pendulum / 22
- **Tema / narator:** morning-clear-city / 
- **Durasi:** 53.1 s
- **Tokoh dan hasil:** Level 1: Tilly (taxi) → smash@obs0; Level 2: Hydro (firetruck) → smash@obs1; Level 3 (juara): Sprinkles (icecream) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-08T20:00:00Z (approve 2026-12-05)
- **Antrian:** SCHEDULED 2026-12-08T20:00:00Z
- **YouTube:** https://www.youtube.com/shorts/bEaQc0JDkmY

## Ep. 204 — `MW_DOMINO_3D_S010_R2`

- **Judul YouTube:** Police Car vs A Wave Of Giant Falling Dominoes! Can Siren Make It? 🁢 | Ep. 204 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S07/E204_2026-12-05_domino/MW_DOMINO_3D_S010_R2.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S07/E204_2026-12-05_domino/MW_DOMINO_3D_S010_R2.json` · audit: `renders/megawheel_arena/S07/E204_2026-12-05_domino/MW_DOMINO_3D_S010_R2_audit.md`
- **Season / seri / seed:** S07 / domino / 10
- **Tema / narator:** night-clear-city / 
- **Durasi:** 47.6 s
- **Tokoh dan hasil:** Level 1: Siren (police) → chop@obs0; Level 2: Titan (bigrig) → chop@obs1; Level 3 (juara): Nitro (f1) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-09T20:00:00Z (approve 2026-12-05)
- **Antrian:** SCHEDULED 2026-12-09T20:00:00Z
- **YouTube:** https://www.youtube.com/shorts/PCel9KVdJwI

## Ep. 205 — `MW_SPLASH_3D_S2450`

- **Judul YouTube:** Will Siren Make It Past the Splash Zone? 🚗💥 NEW 3D Graphics | Ep. 205 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S07/E205_2026-12-05_splash/MW_SPLASH_3D_S2450.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S07/E205_2026-12-05_splash/MW_SPLASH_3D_S2450.json` · audit: `renders/megawheel_arena/S07/E205_2026-12-05_splash/MW_SPLASH_3D_S2450_audit.md`
- **Season / seri / seed:** S07 / splash / 2450
- **Tema / narator:** noon-rain-mountains / 
- **Durasi:** 50.73 s
- **Tokoh dan hasil:** Level 1: Siren (police) → pit@obs0; Level 2: Titan (bigrig) → stuck@obs1; Level 3 (juara): Buster (bus) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-10T00:00:00Z (approve 2026-12-05)
- **Antrian:** SCHEDULED 2026-12-10T00:00:00Z
- **YouTube:** https://www.youtube.com/shorts/t_s1_Qj7QtM

## Ep. 206 — `MW_DUNGEON_3D_S2305`

- **Judul YouTube:** Race Car vs Deadly Dungeon Traps! Can Nitro Make It? 🪓🌋 NEW 3D Graphics | Ep. 206 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S07/E206_2026-12-05_dungeon/MW_DUNGEON_3D_S2305.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S07/E206_2026-12-05_dungeon/MW_DUNGEON_3D_S2305.json` · audit: `renders/megawheel_arena/S07/E206_2026-12-05_dungeon/MW_DUNGEON_3D_S2305_audit.md`
- **Season / seri / seed:** S07 / dungeon / 2305
- **Tema / narator:** noon-clear-volcano / 
- **Durasi:** 47.43 s
- **Tokoh dan hasil:** Level 1: Nitro (f1) → smash@obs0; Level 2: Hydro (firetruck) → chop@obs1; Level 3 (juara): Titan (bigrig) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-10T20:00:00Z (approve 2026-12-05)
- **Antrian:** SCHEDULED 2026-12-10T20:00:00Z
- **YouTube:** https://www.youtube.com/shorts/zNs8OccJSRM

## Ep. 207 — `MW_PENDULUM_3D_S284_R3`

- **Judul YouTube:** Will Siren the Police Car Survive A Giant Swinging Wrecking Ball? 💥 | Ep. 207 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S07/E207_2026-12-06_pendulum/MW_PENDULUM_3D_S284_R3.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S07/E207_2026-12-06_pendulum/MW_PENDULUM_3D_S284_R3.json` · audit: `renders/megawheel_arena/S07/E207_2026-12-06_pendulum/MW_PENDULUM_3D_S284_R3_audit.md`
- **Season / seri / seed:** S07 / pendulum / 284
- **Tema / narator:** noon-clear-city / 
- **Durasi:** 52.13 s
- **Tokoh dan hasil:** Level 1: Siren (police) → smash@obs0; Level 2: Titan (bigrig) → smash@obs1; Level 3 (juara): Tilly (taxi) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-11T00:00:00Z (approve 2026-12-06)
- **Antrian:** SCHEDULED 2026-12-11T00:00:00Z
- **YouTube:** https://www.youtube.com/shorts/8Ha1vyFc5sw

## Ep. 208 — `MW_BUMPS_3D_S2224_R3`

- **Judul YouTube:** Can Nitro Survive Giant Speed Bumps? 🚗💥 NEW 3D Graphics | Ep. 208 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S07/E208_2026-12-06_bumps/MW_BUMPS_3D_S2224_R3.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S07/E208_2026-12-06_bumps/MW_BUMPS_3D_S2224_R3.json` · audit: `renders/megawheel_arena/S07/E208_2026-12-06_bumps/MW_BUMPS_3D_S2224_R3_audit.md`
- **Season / seri / seed:** S07 / bumps / 2224
- **Tema / narator:** morning-clear-countryside / 
- **Durasi:** 50.6 s
- **Tokoh dan hasil:** Level 1: Nitro (f1) → flip@obs0; Level 2: Hydro (firetruck) → stuck@obs1; Level 3 (juara): Grizzly (monster2) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-11T16:00:00Z (approve 2026-12-06)
- **Antrian:** SCHEDULED 2026-12-11T16:00:00Z
- **YouTube:** https://www.youtube.com/shorts/rpphgxIS0fk

## Ep. 209 — `MW_DOMINO_3D_S062_R3`

- **Judul YouTube:** Will Tilly the Taxi Survive A Wave Of Giant Falling Dominoes? 🁢 | Ep. 209 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S07/E209_2026-12-06_domino/MW_DOMINO_3D_S062_R3.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S07/E209_2026-12-06_domino/MW_DOMINO_3D_S062_R3.json` · audit: `renders/megawheel_arena/S07/E209_2026-12-06_domino/MW_DOMINO_3D_S062_R3_audit.md`
- **Season / seri / seed:** S07 / domino / 62
- **Tema / narator:** night-clear-city / 
- **Durasi:** 47.17 s
- **Tokoh dan hasil:** Level 1: Tilly (taxi) → chop@obs0; Level 2: Titan (bigrig) → chop@obs1; Level 3 (juara): Siren (police) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-11T20:00:00Z (approve 2026-12-06)
- **Antrian:** SCHEDULED 2026-12-11T20:00:00Z
- **YouTube:** https://www.youtube.com/shorts/CIjYStqmb_I

## Ep. 210 — `MW_DUNGEON_3D_S2392_R2`

- **Judul YouTube:** Can Nitro Survive Deadly Dungeon Traps? 🚗💥 NEW 3D Graphics | Ep. 210 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S07/E210_2026-12-05_dungeon/MW_DUNGEON_3D_S2392_R2.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S07/E210_2026-12-05_dungeon/MW_DUNGEON_3D_S2392_R2.json` · audit: `renders/megawheel_arena/S07/E210_2026-12-05_dungeon/MW_DUNGEON_3D_S2392_R2_audit.md`
- **Season / seri / seed:** S07 / dungeon / 2392
- **Tema / narator:** morning-clear-volcano / 
- **Durasi:** 51.57 s
- **Tokoh dan hasil:** Level 1: Nitro (f1) → smash@obs0; Level 2: Hydro (firetruck) → chop@obs1; Level 3 (juara): Buster (bus) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-12T17:00:00Z (approve 2026-12-05)
- **Antrian:** SCHEDULED 2026-12-12T17:00:00Z
- **YouTube:** https://www.youtube.com/shorts/QCK_OjKlWYo

## Ep. 211 — `MW_SPLASH_3D_S2225_R2`

- **Judul YouTube:** The Splash Zone: Can Siren Make It? 🚗💥 NEW 3D Graphics | Ep. 211 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S08/E211_2026-12-05_splash/MW_SPLASH_3D_S2225_R2.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S08/E211_2026-12-05_splash/MW_SPLASH_3D_S2225_R2.json` · audit: `renders/megawheel_arena/S08/E211_2026-12-05_splash/MW_SPLASH_3D_S2225_R2_audit.md`
- **Season / seri / seed:** S08 / splash / 2225
- **Tema / narator:** sunset-snow-countryside / 
- **Durasi:** 56.03 s
- **Tokoh dan hasil:** Level 1: Siren (police) → flip@obs0; Level 2: Sprinkles (icecream) → pit@obs1; Level 3 (juara): Hydro (firetruck) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-12T21:00:00Z (approve 2026-12-05)
- **Antrian:** SCHEDULED 2026-12-12T21:00:00Z
- **YouTube:** https://www.youtube.com/shorts/IVd1KaLIof4

## Ep. 212 — `MW_PENDULUM_3D_S289_R2`

- **Judul YouTube:** Can Nitro Survive a Giant Wrecking Ball? 🚗💥 NEW 3D Graphics | Ep. 212 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S08/E212_2026-12-05_pendulum/MW_PENDULUM_3D_S289_R2.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S08/E212_2026-12-05_pendulum/MW_PENDULUM_3D_S289_R2.json` · audit: `renders/megawheel_arena/S08/E212_2026-12-05_pendulum/MW_PENDULUM_3D_S289_R2_audit.md`
- **Season / seri / seed:** S08 / pendulum / 289
- **Tema / narator:** morning-clear-city / 
- **Durasi:** 53.03 s
- **Tokoh dan hasil:** Level 1: Nitro (f1) → smash@obs0; Level 2: Sprinkles (icecream) → smash@obs1; Level 3 (juara): Siren (police) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-13T01:00:00Z (approve 2026-12-05)
- **Antrian:** SCHEDULED 2026-12-13T01:00:00Z
- **YouTube:** https://www.youtube.com/shorts/T65Qnw6ruyk

## Ep. 213 — `MW_BUMPS_3D_S2307_R2`

- **Judul YouTube:** Can Siren the Police Car Survive Giant Speed Bumps? 🚗💥 NEW 3D Graphics | Ep. 213 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S08/E213_2026-12-05_bumps/MW_BUMPS_3D_S2307_R2.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S08/E213_2026-12-05_bumps/MW_BUMPS_3D_S2307_R2.json` · audit: `renders/megawheel_arena/S08/E213_2026-12-05_bumps/MW_BUMPS_3D_S2307_R2_audit.md`
- **Season / seri / seed:** S08 / bumps / 2307
- **Tema / narator:** morning-clear-mountains / 
- **Durasi:** 49.03 s
- **Tokoh dan hasil:** Level 1: Siren (police) → flip@obs0; Level 2: Hydro (firetruck) → stuck@obs1; Level 3 (juara): Grizzly (monster2) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-13T17:00:00Z (approve 2026-12-05)
- **Antrian:** SCHEDULED 2026-12-13T17:00:00Z
- **YouTube:** https://www.youtube.com/shorts/3SNAelVtxk8

## Ep. 214 — `MW_DOMINO_3D_S207_R2`

- **Judul YouTube:** Can Tilly the Taxi Survive A Wave Of Giant Falling Dominoes? 🁢 NEW 3D Graphics | Ep. 214 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S08/E214_2026-12-05_domino/MW_DOMINO_3D_S207_R2.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S08/E214_2026-12-05_domino/MW_DOMINO_3D_S207_R2.json` · audit: `renders/megawheel_arena/S08/E214_2026-12-05_domino/MW_DOMINO_3D_S207_R2_audit.md`
- **Season / seri / seed:** S08 / domino / 207
- **Tema / narator:** night-clear-city / 
- **Durasi:** 47.2 s
- **Tokoh dan hasil:** Level 1: Tilly (taxi) → chop@obs0; Level 2: Sprinkles (icecream) → chop@obs1; Level 3 (juara): Zippy (sports) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-13T21:00:00Z (approve 2026-12-05)
- **Antrian:** SCHEDULED 2026-12-13T21:00:00Z
- **YouTube:** https://www.youtube.com/shorts/iMc6MSWtryE

## Ep. 215 — `MW_DUNGEON_3D_S2440_R2`

- **Judul YouTube:** Can Zippy Survive Deadly Dungeon Traps? 🚗💥 NEW 3D Graphics | Ep. 215 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S08/E215_2026-12-05_dungeon/MW_DUNGEON_3D_S2440_R2.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S08/E215_2026-12-05_dungeon/MW_DUNGEON_3D_S2440_R2.json` · audit: `renders/megawheel_arena/S08/E215_2026-12-05_dungeon/MW_DUNGEON_3D_S2440_R2_audit.md`
- **Season / seri / seed:** S08 / dungeon / 2440
- **Tema / narator:** sunset-clear-volcano / 
- **Durasi:** 50.32 s
- **Tokoh dan hasil:** Level 1: Zippy (sports) → smash@obs0; Level 2: Titan (bigrig) → chop@obs1; Level 3 (juara): Hydro (firetruck) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-14T17:00:00Z (approve 2026-12-05)
- **Antrian:** SCHEDULED 2026-12-14T17:00:00Z
- **YouTube:** https://www.youtube.com/shorts/wGHpQLkqOxY

## Ep. 216 — `MW_PENDULUM_3D_S244_R2`

- **Judul YouTube:** Nitro vs a Giant Wrecking Ball! Who Makes It? 🚗💥 NEW 3D Graphics | Ep. 216 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S08/E216_2026-12-06_pendulum/MW_PENDULUM_3D_S244_R2.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S08/E216_2026-12-06_pendulum/MW_PENDULUM_3D_S244_R2.json` · audit: `renders/megawheel_arena/S08/E216_2026-12-06_pendulum/MW_PENDULUM_3D_S244_R2_audit.md`
- **Season / seri / seed:** S08 / pendulum / 244
- **Tema / narator:** noon-clear-city / 
- **Durasi:** 52.63 s
- **Tokoh dan hasil:** Level 1: Nitro (f1) → smash@obs0; Level 2: Sprinkles (icecream) → smash@obs1; Level 3 (juara): Titan (bigrig) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-14T21:00:00Z (approve 2026-12-06)
- **Antrian:** SCHEDULED 2026-12-14T21:00:00Z
- **YouTube:** https://www.youtube.com/shorts/_Peqda20T2M

## Ep. 217 — `MW_SPLASH_3D_S2344_R2`

- **Judul YouTube:** Can Zippy Survive the Splash Zone? 🚗💥 NEW 3D Graphics | Ep. 217 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S08/E217_2026-12-05_splash/MW_SPLASH_3D_S2344_R2.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S08/E217_2026-12-05_splash/MW_SPLASH_3D_S2344_R2.json` · audit: `renders/megawheel_arena/S08/E217_2026-12-05_splash/MW_SPLASH_3D_S2344_R2_audit.md`
- **Season / seri / seed:** S08 / splash / 2344
- **Tema / narator:** morning-rain-mountains / 
- **Durasi:** 55.4 s
- **Tokoh dan hasil:** Level 1: Zippy (sports) → crash@obs0; Level 2: Hydro (firetruck) → pit@obs1; Level 3 (juara): Grizzly (monster2) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-15T01:00:00Z (approve 2026-12-05)
- **Antrian:** SCHEDULED 2026-12-15T01:00:00Z
- **YouTube:** https://www.youtube.com/shorts/UFAY9lhU_5I

## Ep. 218 — `MW_RACE_3D_S1454`

- **Judul YouTube:** Can Grizzly Survive the Meteors? 🏁 NEW 3D Graphics | Ep. 218 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S08/E218_2026-12-05_race25d/MW_RACE_3D_S1454.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S08/E218_2026-12-05_race25d/MW_RACE_3D_S1454.json` · audit: `renders/megawheel_arena/S08/E218_2026-12-05_race25d/MW_RACE_3D_S1454_audit.md`
- **Season / seri / seed:** S08 / race25d / 1454
- **Tema / narator:** night-clear-beach / 
- **Durasi:** 34.77 s
- **Tokoh dan hasil:** Level 1: Sprinkles (icecream) → p4+laser; Level 2: Grizzly (monster2) → p3+meteor; Level 3 (juara): Tilly (taxi) → p2+dodge; Level 4: Siren (police) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-08T16:00:00Z (approve 2026-12-05)
- **Antrian:** SCHEDULED 2026-12-08T16:00:00Z
- **YouTube:** https://www.youtube.com/shorts/PO_XBH_BqDc

## Ep. 219 — `MW_SMASH_3D_S5757`

- **Judul YouTube:** Guest Star Zippy Joins the Smash Arena! Who Survives? 💥 NEW 3D Graphics | Ep. 219 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S08/E219_2026-12-05_smash25d/MW_SMASH_3D_S5757.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S08/E219_2026-12-05_smash25d/MW_SMASH_3D_S5757.json` · audit: `renders/megawheel_arena/S08/E219_2026-12-05_smash25d/MW_SMASH_3D_S5757_audit.md`
- **Season / seri / seed:** S08 / smash25d / 5757
- **Tema / narator:** morning-snow-mountains / 
- **Durasi:** 35.63 s
- **Tokoh dan hasil:** Level 1: Titan (bigrig) → p4+wreck; Level 2: Grizzly (monster2) → win; Level 3 (juara): Nitro (f1) → p3+wreck; Level 4: Zippy (sports) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-12-12T01:00:00Z (approve 2026-12-05)
- **Antrian:** SCHEDULED 2026-12-12T01:00:00Z
- **YouTube:** https://www.youtube.com/shorts/p-wefyNUEuY

## Ep. 220 — `MW_RACE_3D_S2460_R2`

- **Judul YouTube:** Can Tilly Survive the Ice Dragon? 🏁 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S08/E220_2026-12-06_race25d/MW_RACE_3D_S2460_R2.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S08/E220_2026-12-06_race25d/MW_RACE_3D_S2460_R2.json` · audit: `renders/megawheel_arena/S08/E220_2026-12-06_race25d/MW_RACE_3D_S2460_R2_audit.md`
- **Season / seri / seed:** S08 / race25d / 2460
- **Tema / narator:** sunset-clear-desert / 
- **Durasi:** 36.53 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → p2; Level 2: Rocky (monster) → p3+puddle+dodge; Level 3 (juara): Zippy (sports) → win; Level 4: Tilly (taxi) → p4+dragon_ice
- **Status:** UPLOADED_SCHEDULED 2026-12-09T17:00:00Z (approve 2026-12-07)
- **Antrian:** SCHEDULED 2026-12-09T17:00:00Z
- **YouTube:** https://www.youtube.com/shorts/AcyvNwjPNC0

## Ep. 221 — `MW_RACE_3D_S2485`

- **Judul YouTube:** Zippy Meets the Oil Slick! Who Wins the Race? 🏁 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S08/E221_2026-12-06_race25d/MW_RACE_3D_S2485.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S08/E221_2026-12-06_race25d/MW_RACE_3D_S2485.json` · audit: `renders/megawheel_arena/S08/E221_2026-12-06_race25d/MW_RACE_3D_S2485_audit.md`
- **Season / seri / seed:** S08 / race25d / 2485
- **Tema / narator:** night-rain-countryside / 
- **Durasi:** 33.27 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → p4+pothole; Level 2: Rocky (monster) → p2+dodge; Level 3 (juara): Nitro (f1) → win; Level 4: Zippy (sports) → p3+oil
- **Status:** UPLOADED_SCHEDULED 2026-12-10T17:00:00Z (approve 2026-12-07)
- **Antrian:** SCHEDULED 2026-12-10T17:00:00Z
- **YouTube:** https://www.youtube.com/shorts/ZEQN9cFI5o0

## Ep. 222 — `MW_SMASH_3D_S7452`

- **Judul YouTube:** Guest Star Nitro Joins the Smash Arena! Who Survives? 💥 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S08/E222_2026-12-08_smash25d/MW_SMASH_3D_S7452.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S08/E222_2026-12-08_smash25d/MW_SMASH_3D_S7452.json` · audit: `renders/megawheel_arena/S08/E222_2026-12-08_smash25d/MW_SMASH_3D_S7452_audit.md`
- **Season / seri / seed:** S08 / smash25d / 7452
- **Tema / narator:** sunset-clear-desert / 
- **Durasi:** 28.73 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → win; Level 2: Rocky (monster) → p4+wreck; Level 3 (juara): Tilly (taxi) → p3+wreck; Level 4: Nitro (f1) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-12-14T01:00:00Z (approve 2026-12-08)
- **Antrian:** SCHEDULED 2026-12-14T01:00:00Z
- **YouTube:** https://www.youtube.com/shorts/-EHoxMmih90

## Ep. 223 — `MW_BUMPS_3D_S2520_R4`

- **Judul YouTube:** Can Tilly the Taxi Survive Giant Speed Bumps? 🚗💥 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S08/E223_2026-12-10_bumps/MW_BUMPS_3D_S2520_R4.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S08/E223_2026-12-10_bumps/MW_BUMPS_3D_S2520_R4.json` · audit: `renders/megawheel_arena/S08/E223_2026-12-10_bumps/MW_BUMPS_3D_S2520_R4_audit.md`
- **Season / seri / seed:** S08 / bumps / 2520
- **Tema / narator:** sunset-clear-desert / 
- **Durasi:** 52.76 s
- **Tokoh dan hasil:** Level 1: Tilly (taxi) → flip@obs0; Level 2: Buster (bus) → flip@obs1; Level 3 (juara): Rocky (monster) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-15T17:00:00Z (approve 2026-12-13)
- **Antrian:** SCHEDULED 2026-12-15T17:00:00Z
- **YouTube:** https://www.youtube.com/shorts/-hxaIXuVKb0

## Ep. 224 — `MW_DOMINO_3D_S312`

- **Judul YouTube:** Siren vs Giant Falling Dominoes! Who Makes It? 🚗💥 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S08/E224_2026-12-10_domino/MW_DOMINO_3D_S312.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S08/E224_2026-12-10_domino/MW_DOMINO_3D_S312.json` · audit: `renders/megawheel_arena/S08/E224_2026-12-10_domino/MW_DOMINO_3D_S312_audit.md`
- **Season / seri / seed:** S08 / domino / 312
- **Tema / narator:** night-clear-city / 
- **Durasi:** 48.89 s
- **Tokoh dan hasil:** Level 1: Siren (police) → chop@obs0; Level 2: Sprinkles (icecream) → chop@obs1; Level 3 (juara): Tilly (taxi) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-16T17:00:00Z (approve 2026-12-13)
- **Antrian:** SCHEDULED 2026-12-16T17:00:00Z
- **YouTube:** https://www.youtube.com/shorts/303cq1aJKPI

## Ep. 225 — `MW_PENDULUM_3D_S445`

- **Judul YouTube:** Sports Car vs A Giant Swinging Wrecking Ball! Can Zippy Make It? 💥 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S08/E225_2026-12-10_pendulum/MW_PENDULUM_3D_S445.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S08/E225_2026-12-10_pendulum/MW_PENDULUM_3D_S445.json` · audit: `renders/megawheel_arena/S08/E225_2026-12-10_pendulum/MW_PENDULUM_3D_S445_audit.md`
- **Season / seri / seed:** S08 / pendulum / 445
- **Tema / narator:** noon-clear-city / 
- **Durasi:** 52.38 s
- **Tokoh dan hasil:** Level 1: Zippy (sports) → smash@obs0; Level 2: Hydro (firetruck) → smash@obs1; Level 3 (juara): Sprinkles (icecream) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-17T17:00:00Z (approve 2026-12-13)
- **Antrian:** SCHEDULED 2026-12-17T17:00:00Z
- **YouTube:** https://www.youtube.com/shorts/ykhT1vjSpuc

## Ep. 226 — `MW_SPLASH_3D_S2714`

- **Judul YouTube:** Will Nitro the Race Car Survive Slippery Splash Zone? 💦🚗 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S08/E226_2026-12-10_splash/MW_SPLASH_3D_S2714.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S08/E226_2026-12-10_splash/MW_SPLASH_3D_S2714.json` · audit: `renders/megawheel_arena/S08/E226_2026-12-10_splash/MW_SPLASH_3D_S2714_audit.md`
- **Season / seri / seed:** S08 / splash / 2714
- **Tema / narator:** noon-clear-beach / 
- **Durasi:** 52.28 s
- **Tokoh dan hasil:** Level 1: Nitro (f1) → crash@obs0; Level 2: Buster (bus) → crash@obs1; Level 3 (juara): Titan (bigrig) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-18T17:00:00Z (approve 2026-12-13)
- **Antrian:** SCHEDULED 2026-12-18T17:00:00Z
- **YouTube:** https://www.youtube.com/shorts/L7J27RWSZjM

## Ep. 227 — `MW_BUMPS_3D_S2701`

- **Judul YouTube:** Tilly vs Giant Speed Bumps! Who Makes It? 🚗💥 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S08/E227_2026-12-10_bumps/MW_BUMPS_3D_S2701.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S08/E227_2026-12-10_bumps/MW_BUMPS_3D_S2701.json` · audit: `renders/megawheel_arena/S08/E227_2026-12-10_bumps/MW_BUMPS_3D_S2701_audit.md`
- **Season / seri / seed:** S08 / bumps / 2701
- **Tema / narator:** night-clear-countryside / 
- **Durasi:** 49.86 s
- **Tokoh dan hasil:** Level 1: Tilly (taxi) → flip@obs0; Level 2: Sprinkles (icecream) → stuck@obs1; Level 3 (juara): Rocky (monster) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-19T17:00:00Z (approve 2026-12-13)
- **Antrian:** SCHEDULED 2026-12-19T17:00:00Z
- **YouTube:** https://www.youtube.com/shorts/XKSHAWLVcIU

## Ep. 228 — `MW_SPLASH_3D_S2802`

- **Judul YouTube:** Will Nitro Make It Past the Splash Zone? 🚗💥 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S08/E228_2026-12-10_splash/MW_SPLASH_3D_S2802.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S08/E228_2026-12-10_splash/MW_SPLASH_3D_S2802.json` · audit: `renders/megawheel_arena/S08/E228_2026-12-10_splash/MW_SPLASH_3D_S2802_audit.md`
- **Season / seri / seed:** S08 / splash / 2802
- **Tema / narator:** noon-rain-beach / 
- **Durasi:** 48.86 s
- **Tokoh dan hasil:** Level 1: Nitro (f1) → crash@obs0; Level 2: Buster (bus) → crash@obs1; Level 3 (juara): Sprinkles (icecream) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-20T17:00:00Z (approve 2026-12-13)
- **Antrian:** SCHEDULED 2026-12-20T17:00:00Z
- **YouTube:** https://www.youtube.com/shorts/WnwOU7AOgm4

## Ep. 229 — `MW_PENDULUM_3D_S469`

- **Judul YouTube:** Can Zippy Survive a Giant Wrecking Ball? 🚗💥 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S08/E229_2026-12-10_pendulum/MW_PENDULUM_3D_S469.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S08/E229_2026-12-10_pendulum/MW_PENDULUM_3D_S469.json` · audit: `renders/megawheel_arena/S08/E229_2026-12-10_pendulum/MW_PENDULUM_3D_S469_audit.md`
- **Season / seri / seed:** S08 / pendulum / 469
- **Tema / narator:** morning-clear-city / 
- **Durasi:** 49.94 s
- **Tokoh dan hasil:** Level 1: Zippy (sports) → smash@obs0; Level 2: Hydro (firetruck) → smash@obs1; Level 3 (juara): Titan (bigrig) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-21T17:00:00Z (approve 2026-12-13)
- **Antrian:** SCHEDULED 2026-12-21T17:00:00Z
- **YouTube:** https://www.youtube.com/shorts/FIJZMwPljvI

## Ep. 230 — `MW_DUNGEON_3D_S2715`

- **Judul YouTube:** Will Zippy Make It Past Deadly Dungeon Traps? 🚗💥 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S08/E230_2026-12-10_dungeon/MW_DUNGEON_3D_S2715.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S08/E230_2026-12-10_dungeon/MW_DUNGEON_3D_S2715.json` · audit: `renders/megawheel_arena/S08/E230_2026-12-10_dungeon/MW_DUNGEON_3D_S2715_audit.md`
- **Season / seri / seed:** S08 / dungeon / 2715
- **Tema / narator:** sunset-clear-volcano / 
- **Durasi:** 49.19 s
- **Tokoh dan hasil:** Level 1: Zippy (sports) → smash@obs0; Level 2: Hydro (firetruck) → chop@obs1; Level 3 (juara): Buster (bus) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-22T17:00:00Z (approve 2026-12-13)
- **Antrian:** SCHEDULED 2026-12-22T17:00:00Z
- **YouTube:** https://www.youtube.com/shorts/yD9iHco7zuA

## Ep. 231 — `MW_SMASH_3D_S9111`

- **Judul YouTube:** Race Champion Sprinkles Crashes the Smash Arena! 💥 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S08/E231_2026-12-10_smash25d/MW_SMASH_3D_S9111.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S08/E231_2026-12-10_smash25d/MW_SMASH_3D_S9111.json` · audit: `renders/megawheel_arena/S08/E231_2026-12-10_smash25d/MW_SMASH_3D_S9111_audit.md`
- **Season / seri / seed:** S08 / smash25d / 9111
- **Tema / narator:** noon-clear-beach / 
- **Durasi:** 35.81 s
- **Tokoh dan hasil:** Level 1: Grizzly (monster2) → p4+wreck; Level 2: Zippy (sports) → p3+wreck; Level 3 (juara): Siren (police) → win; Level 4: Sprinkles (icecream) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-12-16T01:00:00Z (approve 2026-12-13)
- **Antrian:** SCHEDULED 2026-12-16T01:00:00Z
- **YouTube:** https://www.youtube.com/shorts/eECmKduAkkw

## Ep. 232 — `MW_SMASH_3D_S8869`

- **Judul YouTube:** Guest Star Hydro Joins the Smash Arena! Who Survives? 💥 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S08/E232_2026-12-10_smash25d/MW_SMASH_3D_S8869.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S08/E232_2026-12-10_smash25d/MW_SMASH_3D_S8869.json` · audit: `renders/megawheel_arena/S08/E232_2026-12-10_smash25d/MW_SMASH_3D_S8869_audit.md`
- **Season / seri / seed:** S08 / smash25d / 8869
- **Tema / narator:** noon-clear-countryside / 
- **Durasi:** 35.43 s
- **Tokoh dan hasil:** Level 1: Grizzly (monster2) → p4+wreck; Level 2: Zippy (sports) → win; Level 3 (juara): Nitro (f1) → p3+wreck; Level 4: Hydro (firetruck) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-12-21T01:00:00Z (approve 2026-12-13)
- **Antrian:** SCHEDULED 2026-12-21T01:00:00Z
- **YouTube:** https://www.youtube.com/shorts/vCE7FJ8W0mU

## Ep. 233 — `MW_SMASH_3D_S8650`

- **Judul YouTube:** Guest Star Sprinkles Joins the Smash Arena! Who Survives? 💥 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S08/E233_2026-12-10_smash25d/MW_SMASH_3D_S8650.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S08/E233_2026-12-10_smash25d/MW_SMASH_3D_S8650.json` · audit: `renders/megawheel_arena/S08/E233_2026-12-10_smash25d/MW_SMASH_3D_S8650_audit.md`
- **Season / seri / seed:** S08 / smash25d / 8650
- **Tema / narator:** sunset-rain-beach / 
- **Durasi:** 35.97 s
- **Tokoh dan hasil:** Level 1: Rocky (monster) → win; Level 2: Zippy (sports) → p4+wreck; Level 3 (juara): Nitro (f1) → p3+wreck; Level 4: Sprinkles (icecream) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-12-23T01:00:00Z (approve 2026-12-13)
- **Antrian:** SCHEDULED 2026-12-23T01:00:00Z
- **YouTube:** https://www.youtube.com/shorts/FQ5tyNG27HM

## Ep. 234 — `MW_RACE_3D_S2693_R2`

- **Judul YouTube:** Will Zippy Make It Past Falling Containers? 🏁 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S08/E234_2026-12-11_race25d/MW_RACE_3D_S2693_R2.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S08/E234_2026-12-11_race25d/MW_RACE_3D_S2693_R2.json` · audit: `renders/megawheel_arena/S08/E234_2026-12-11_race25d/MW_RACE_3D_S2693_R2_audit.md`
- **Season / seri / seed:** S08 / race25d / 2693
- **Tema / narator:** noon-clear-mountains / 
- **Durasi:** 35.53 s
- **Tokoh dan hasil:** Level 1: Sprinkles (icecream) → p3; Level 2: Grizzly (monster2) → win; Level 3 (juara): Tilly (taxi) → p2+meteor; Level 4: Zippy (sports) → p4+container+dodge
- **Status:** UPLOADED_SCHEDULED 2026-12-15T21:00:00Z (approve 2026-12-13)
- **Antrian:** SCHEDULED 2026-12-15T21:00:00Z
- **YouTube:** https://www.youtube.com/shorts/VTffgBE_3P8

## Ep. 235 — `MW_RACE_3D_S2854_R2`

- **Judul YouTube:** Can Nitro Survive the Fire Dragon? 🏁 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S08/E235_2026-12-11_race25d/MW_RACE_3D_S2854_R2.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S08/E235_2026-12-11_race25d/MW_RACE_3D_S2854_R2.json` · audit: `renders/megawheel_arena/S08/E235_2026-12-11_race25d/MW_RACE_3D_S2854_R2_audit.md`
- **Season / seri / seed:** S08 / race25d / 2854
- **Tema / narator:** morning-clear-countryside / 
- **Durasi:** 32.61 s
- **Tokoh dan hasil:** Level 1: Hydro (firetruck) → p2; Level 2: Rocky (monster) → win; Level 3 (juara): Tilly (taxi) → p3+pothole; Level 4: Nitro (f1) → p4+dragon_fire+dodge
- **Status:** UPLOADED_SCHEDULED 2026-12-16T21:00:00Z (approve 2026-12-13)
- **Antrian:** SCHEDULED 2026-12-16T21:00:00Z
- **YouTube:** https://www.youtube.com/shorts/926gCtnl0Qg

## Ep. 236 — `MW_RACE_3D_S2583_R2`

- **Judul YouTube:** Sprinkles vs the Oil Slick! Who Wins the Race? 🏁 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S08/E236_2026-12-11_race25d/MW_RACE_3D_S2583_R2.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S08/E236_2026-12-11_race25d/MW_RACE_3D_S2583_R2.json` · audit: `renders/megawheel_arena/S08/E236_2026-12-11_race25d/MW_RACE_3D_S2583_R2_audit.md`
- **Season / seri / seed:** S08 / race25d / 2583
- **Tema / narator:** noon-clear-beach / 
- **Durasi:** 37.01 s
- **Tokoh dan hasil:** Level 1: Sprinkles (icecream) → p3+oil; Level 2: Rocky (monster) → p2+dodge; Level 3 (juara): Tilly (taxi) → win; Level 4: Siren (police) → p4+dragon_ice
- **Status:** UPLOADED_SCHEDULED 2026-12-22T21:00:00Z (approve 2026-12-13)
- **Antrian:** SCHEDULED 2026-12-22T21:00:00Z
- **YouTube:** https://www.youtube.com/shorts/NfuHpllhzuM

## Ep. 237 — `MW_SMASH_3D_S8661`

- **Judul YouTube:** Guest Star Tilly Joins the Smash Arena! Who Survives? 💥 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S08/E237_2026-12-11_smash25d/MW_SMASH_3D_S8661.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S08/E237_2026-12-11_smash25d/MW_SMASH_3D_S8661.json` · audit: `renders/megawheel_arena/S08/E237_2026-12-11_smash25d/MW_SMASH_3D_S8661_audit.md`
- **Season / seri / seed:** S08 / smash25d / 8661
- **Tema / narator:** night-clear-beach / 
- **Durasi:** 34.81 s
- **Tokoh dan hasil:** Level 1: Sprinkles (icecream) → win; Level 2: Grizzly (monster2) → p4+wreck; Level 3 (juara): Siren (police) → p3+wreck; Level 4: Tilly (taxi) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-12-17T01:00:00Z (approve 2026-12-13)
- **Antrian:** SCHEDULED 2026-12-17T01:00:00Z
- **YouTube:** https://www.youtube.com/shorts/SeYXy2Axosw

## Ep. 238 — `MW_SMASH_3D_S8779`

- **Judul YouTube:** Guest Star Grizzly Joins the Smash Arena! Who Survives? 💥 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S08/E238_2026-12-11_smash25d/MW_SMASH_3D_S8779.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S08/E238_2026-12-11_smash25d/MW_SMASH_3D_S8779.json` · audit: `renders/megawheel_arena/S08/E238_2026-12-11_smash25d/MW_SMASH_3D_S8779_audit.md`
- **Season / seri / seed:** S08 / smash25d / 8779
- **Tema / narator:** night-rain-countryside / 
- **Durasi:** 33.03 s
- **Tokoh dan hasil:** Level 1: Titan (bigrig) → win; Level 2: Nitro (f1) → p4+wreck; Level 3 (juara): Zippy (sports) → p3+wreck; Level 4: Grizzly (monster2) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-12-18T01:00:00Z (approve 2026-12-13)
- **Antrian:** SCHEDULED 2026-12-18T01:00:00Z
- **YouTube:** https://www.youtube.com/shorts/_P8cFYt39PY

## Ep. 239 — `MW_SMASH_3D_S8905`

- **Judul YouTube:** Who Survives the Lava Smash Arena? 💥 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S08/E239_2026-12-11_smash25d/MW_SMASH_3D_S8905.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S08/E239_2026-12-11_smash25d/MW_SMASH_3D_S8905.json` · audit: `renders/megawheel_arena/S08/E239_2026-12-11_smash25d/MW_SMASH_3D_S8905_audit.md`
- **Season / seri / seed:** S08 / smash25d / 8905
- **Tema / narator:** night-snow-countryside / 
- **Durasi:** 35.97 s
- **Tokoh dan hasil:** Level 1: Hydro (firetruck) → win; Level 2: Rocky (monster) → p4+wreck; Level 3 (juara): Zippy (sports) → p3+wreck; Level 4: Siren (police) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-12-19T01:00:00Z (approve 2026-12-13)
- **Antrian:** SCHEDULED 2026-12-19T01:00:00Z
- **YouTube:** https://www.youtube.com/shorts/akgsBZZVw4s

## Ep. 240 — `MW_SMASH_3D_S8797`

- **Judul YouTube:** Race Champion Rocky Crashes the Smash Arena! 💥 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S08/E240_2026-12-11_smash25d/MW_SMASH_3D_S8797.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S08/E240_2026-12-11_smash25d/MW_SMASH_3D_S8797.json` · audit: `renders/megawheel_arena/S08/E240_2026-12-11_smash25d/MW_SMASH_3D_S8797_audit.md`
- **Season / seri / seed:** S08 / smash25d / 8797
- **Tema / narator:** night-rain-beach / 
- **Durasi:** 35.83 s
- **Tokoh dan hasil:** Level 1: Titan (bigrig) → p4+wreck; Level 2: Nitro (f1) → win; Level 3 (juara): Siren (police) → p3+wreck; Level 4: Rocky (monster) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-12-20T01:00:00Z (approve 2026-12-13)
- **Antrian:** SCHEDULED 2026-12-20T01:00:00Z
- **YouTube:** https://www.youtube.com/shorts/AZc6zcAnIq4

## Ep. 241 — `MW_SMASH_3D_S8732`

- **Judul YouTube:** School Bus vs Monster Truck vs Police Car vs Taxi! Who Survives? 💥 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S09/E241_2026-12-11_smash25d/MW_SMASH_3D_S8732.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S09/E241_2026-12-11_smash25d/MW_SMASH_3D_S8732.json` · audit: `renders/megawheel_arena/S09/E241_2026-12-11_smash25d/MW_SMASH_3D_S8732_audit.md`
- **Season / seri / seed:** S09 / smash25d / 8732
- **Tema / narator:** night-clear-mountains / 
- **Durasi:** 34.67 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → p4+wreck; Level 2: Grizzly (monster2) → win; Level 3 (juara): Siren (police) → p3+wreck; Level 4: Tilly (taxi) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-12-22T01:00:00Z (approve 2026-12-13)
- **Antrian:** SCHEDULED 2026-12-22T01:00:00Z
- **YouTube:** https://www.youtube.com/shorts/mHq0GW2OUQs

## Ep. 242 — `MW_RACE_3D_S2525_R2`

- **Judul YouTube:** Titan vs the Ice Dragon! Who Wins the Race? 🏁 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S09/E242_2026-12-12_race25d/MW_RACE_3D_S2525_R2.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S09/E242_2026-12-12_race25d/MW_RACE_3D_S2525_R2.json` · audit: `renders/megawheel_arena/S09/E242_2026-12-12_race25d/MW_RACE_3D_S2525_R2_audit.md`
- **Season / seri / seed:** S09 / race25d / 2525
- **Tema / narator:** sunset-clear-beach / 
- **Durasi:** 35.07 s
- **Tokoh dan hasil:** Level 1: Titan (bigrig) → p4+dragon_ice; Level 2: Siren (police) → p3+meteor; Level 3 (juara): Tilly (taxi) → win; Level 4: Rocky (monster) → p2+dodge
- **Status:** UPLOADED_SCHEDULED 2026-12-17T21:00:00Z (approve 2026-12-13)
- **Antrian:** SCHEDULED 2026-12-17T21:00:00Z
- **YouTube:** https://www.youtube.com/shorts/DGSpBOgrq0o

## Ep. 243 — `MW_RACE_3D_S2488_R2`

- **Judul YouTube:** Will Siren Make It Past Falling Containers? 🏁 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S09/E243_2026-12-12_race25d/MW_RACE_3D_S2488_R2.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S09/E243_2026-12-12_race25d/MW_RACE_3D_S2488_R2.json` · audit: `renders/megawheel_arena/S09/E243_2026-12-12_race25d/MW_RACE_3D_S2488_R2_audit.md`
- **Season / seri / seed:** S09 / race25d / 2488
- **Tema / narator:** morning-clear-desert / 
- **Durasi:** 34.93 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → p3+ramp; Level 2: Zippy (sports) → win; Level 3 (juara): Siren (police) → p4+container; Level 4: Grizzly (monster2) → p2+dodge
- **Status:** UPLOADED_SCHEDULED 2026-12-18T21:00:00Z (approve 2026-12-13)
- **Antrian:** SCHEDULED 2026-12-18T21:00:00Z
- **YouTube:** https://www.youtube.com/shorts/ZFkSdJIxzeA

## Ep. 244 — `MW_RACE_3D_S2551_R2`

- **Judul YouTube:** Can Buster Survive the Fire Dragon? 🏁 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S09/E244_2026-12-12_race25d/MW_RACE_3D_S2551_R2.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S09/E244_2026-12-12_race25d/MW_RACE_3D_S2551_R2.json` · audit: `renders/megawheel_arena/S09/E244_2026-12-12_race25d/MW_RACE_3D_S2551_R2_audit.md`
- **Season / seri / seed:** S09 / race25d / 2551
- **Tema / narator:** noon-rain-city / 
- **Durasi:** 33.83 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → p4+dragon_fire; Level 2: Nitro (f1) → p3+dragon_ice; Level 3 (juara): Siren (police) → win; Level 4: Grizzly (monster2) → p2+dodge
- **Status:** UPLOADED_SCHEDULED 2026-12-19T21:00:00Z (approve 2026-12-13)
- **Antrian:** SCHEDULED 2026-12-19T21:00:00Z
- **YouTube:** https://www.youtube.com/shorts/HQ1kk1FF7Ag

## Ep. 245 — `MW_RACE_3D_S2562_R2`

- **Judul YouTube:** Can Nitro Survive the Laser? 🏁 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S09/E245_2026-12-13_race25d/MW_RACE_3D_S2562_R2.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S09/E245_2026-12-13_race25d/MW_RACE_3D_S2562_R2.json` · audit: `renders/megawheel_arena/S09/E245_2026-12-13_race25d/MW_RACE_3D_S2562_R2_audit.md`
- **Season / seri / seed:** S09 / race25d / 2562
- **Tema / narator:** night-clear-mountains / 
- **Durasi:** 32.2 s
- **Tokoh dan hasil:** Level 1: Hydro (firetruck) → p3; Level 2: Grizzly (monster2) → win; Level 3 (juara): Nitro (f1) → p2+laser; Level 4: Zippy (sports) → p4+pothole+dodge
- **Status:** UPLOADED_SCHEDULED 2026-12-20T21:00:00Z (approve 2026-12-13)
- **Antrian:** SCHEDULED 2026-12-20T21:00:00Z
- **YouTube:** https://www.youtube.com/shorts/1fIlzEOcLAs

## Ep. 246 — `MW_RACE_3D_S2502`

- **Judul YouTube:** Can Titan Survive the Crusher? 🏁 #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S09/E246_2026-12-13_race25d/MW_RACE_3D_S2502.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S09/E246_2026-12-13_race25d/MW_RACE_3D_S2502.json` · audit: `renders/megawheel_arena/S09/E246_2026-12-13_race25d/MW_RACE_3D_S2502_audit.md`
- **Season / seri / seed:** S09 / race25d / 2502
- **Tema / narator:** morning-snow-countryside / 
- **Durasi:** 35.23 s
- **Tokoh dan hasil:** Level 1: Titan (bigrig) → p3+crusher; Level 2: Rocky (monster) → p4+ufo; Level 3 (juara): Nitro (f1) → win; Level 4: Tilly (taxi) → p2+dodge
- **Status:** UPLOADED_SCHEDULED 2026-12-21T21:00:00Z (approve 2026-12-13)
- **Antrian:** SCHEDULED 2026-12-21T21:00:00Z
- **YouTube:** https://www.youtube.com/shorts/MLKRCxfzyFE

## Ep. 247 — `MW_DOMINO_3D_S603`

- **Judul YouTube:** 🎆 New Year: Giant Falling Dominoes: Can Tilly Make It? 🚗💥 #NewYear #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S09/E247_2026-12-19_domino/MW_DOMINO_3D_S603.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S09/E247_2026-12-19_domino/MW_DOMINO_3D_S603.json` · audit: `renders/megawheel_arena/S09/E247_2026-12-19_domino/MW_DOMINO_3D_S603_audit.md`
- **Season / seri / seed:** S09 / domino / 603
- **Tema / narator:** night-clear-city / 
- **Durasi:** 47.99 s
- **Tokoh dan hasil:** Level 1: Tilly (taxi) → chop@obs0; Level 2: Buster (bus) → chop@obs1; Level 3 (juara): Nitro (f1) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-23T17:00:00Z (approve 2026-12-22)
- **Antrian:** SCHEDULED 2026-12-23T17:00:00Z
- **YouTube:** https://www.youtube.com/shorts/zGY3oOPkAQU

## Ep. 248 — `MW_RACE_3D_S3778`

- **Judul YouTube:** 🎆 New Year: Can Buster Survive Falling Containers? 🏁 #NewYear #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S09/E248_2026-12-19_race25d/MW_RACE_3D_S3778.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S09/E248_2026-12-19_race25d/MW_RACE_3D_S3778.json` · audit: `renders/megawheel_arena/S09/E248_2026-12-19_race25d/MW_RACE_3D_S3778_audit.md`
- **Season / seri / seed:** S09 / race25d / 3778
- **Tema / narator:** night-clear-desert / 
- **Durasi:** 34.27 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → p4+container; Level 2: Rocky (monster) → p3+meteor; Level 3 (juara): Tilly (taxi) → p2+dodge; Level 4: Zippy (sports) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-23T21:00:00Z (approve 2026-12-22)
- **Antrian:** SCHEDULED 2026-12-23T21:00:00Z
- **YouTube:** https://www.youtube.com/shorts/0r1CgDwe4nw

## Ep. 249 — `MW_SMASH_3D_S10193`

- **Judul YouTube:** 🎆 New Year: School Bus vs Monster Truck vs Taxi vs Police Car! Who Survives? 💥 #NewYear #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S09/E249_2026-12-19_smash25d/MW_SMASH_3D_S10193.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S09/E249_2026-12-19_smash25d/MW_SMASH_3D_S10193.json` · audit: `renders/megawheel_arena/S09/E249_2026-12-19_smash25d/MW_SMASH_3D_S10193_audit.md`
- **Season / seri / seed:** S09 / smash25d / 10193
- **Tema / narator:** night-clear-beach / 
- **Durasi:** 37.01 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → p4+wreck; Level 2: Rocky (monster) → p3+wreck; Level 3 (juara): Tilly (taxi) → p2+wreck; Level 4: Siren (police) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-24T01:00:00Z (approve 2026-12-22)
- **Antrian:** SCHEDULED 2026-12-24T01:00:00Z
- **YouTube:** https://www.youtube.com/shorts/EvVBbyde_sc

## Ep. 250 — `MW_BUMPS_3D_S3317`

- **Judul YouTube:** 🎆 New Year: Will Siren Make It Past Giant Speed Bumps? 🚗💥 #NewYear #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S09/E250_2026-12-19_bumps/MW_BUMPS_3D_S3317.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S09/E250_2026-12-19_bumps/MW_BUMPS_3D_S3317.json` · audit: `renders/megawheel_arena/S09/E250_2026-12-19_bumps/MW_BUMPS_3D_S3317_audit.md`
- **Season / seri / seed:** S09 / bumps / 3317
- **Tema / narator:** night-clear-countryside / 
- **Durasi:** 50.89 s
- **Tokoh dan hasil:** Level 1: Siren (police) → flip@obs0; Level 2: Titan (bigrig) → stuck@obs1; Level 3 (juara): Rocky (monster) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-24T17:00:00Z (approve 2026-12-22)
- **Antrian:** SCHEDULED 2026-12-24T17:00:00Z
- **YouTube:** https://www.youtube.com/shorts/L9jQD3by7x8

## Ep. 251 — `MW_RACE_3D_S3995`

- **Judul YouTube:** 🎆 New Year: Can Buster Survive the Laser? 🏁 #NewYear #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S09/E251_2026-12-19_race25d/MW_RACE_3D_S3995.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S09/E251_2026-12-19_race25d/MW_RACE_3D_S3995.json` · audit: `renders/megawheel_arena/S09/E251_2026-12-19_race25d/MW_RACE_3D_S3995_audit.md`
- **Season / seri / seed:** S09 / race25d / 3995
- **Tema / narator:** sunset-rain-city / 
- **Durasi:** 33.13 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → p4+laser; Level 2: Rocky (monster) → p3+puddle; Level 3 (juara): Tilly (taxi) → p2+dodge; Level 4: Siren (police) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-24T21:00:00Z (approve 2026-12-22)
- **Antrian:** SCHEDULED 2026-12-24T21:00:00Z
- **YouTube:** https://www.youtube.com/shorts/o8DdlsUwZyg

## Ep. 252 — `MW_SMASH_3D_S10002`

- **Judul YouTube:** 🎆 New Year: Guest Star Buster Joins the Smash Arena! Who Survives? 💥 #NewYear #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S09/E252_2026-12-19_smash25d/MW_SMASH_3D_S10002.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S09/E252_2026-12-19_smash25d/MW_SMASH_3D_S10002.json` · audit: `renders/megawheel_arena/S09/E252_2026-12-19_smash25d/MW_SMASH_3D_S10002_audit.md`
- **Season / seri / seed:** S09 / smash25d / 10002
- **Tema / narator:** sunset-clear-desert / 
- **Durasi:** 36.47 s
- **Tokoh dan hasil:** Level 1: Grizzly (monster2) → p4+wreck; Level 2: Tilly (taxi) → p3+wreck; Level 3 (juara): Nitro (f1) → p2+wreck; Level 4: Buster (bus) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-25T01:00:00Z (approve 2026-12-22)
- **Antrian:** SCHEDULED 2026-12-25T01:00:00Z
- **YouTube:** https://www.youtube.com/shorts/f_3Ttn4Ir_M

## Ep. 253 — `MW_SPLASH_3D_S3236`

- **Judul YouTube:** 🎆 New Year: Will Tilly the Taxi Survive Slippery Splash Zone? 💦🚗 #NewYear #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S09/E253_2026-12-19_splash/MW_SPLASH_3D_S3236.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S09/E253_2026-12-19_splash/MW_SPLASH_3D_S3236.json` · audit: `renders/megawheel_arena/S09/E253_2026-12-19_splash/MW_SPLASH_3D_S3236_audit.md`
- **Season / seri / seed:** S09 / splash / 3236
- **Tema / narator:** sunset-clear-mountains / 
- **Durasi:** 55.23 s
- **Tokoh dan hasil:** Level 1: Tilly (taxi) → crash@obs0; Level 2: Hydro (firetruck) → pit@obs1; Level 3 (juara): Grizzly (monster2) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-25T17:00:00Z (approve 2026-12-22)
- **Antrian:** SCHEDULED 2026-12-25T17:00:00Z
- **YouTube:** https://www.youtube.com/shorts/0VlegO2XcIM

## Ep. 254 — `MW_RACE_3D_S4035`

- **Judul YouTube:** 🎆 New Year: Tilly vs the Ice Dragon! Who Wins the Race? 🏁 #NewYear #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S09/E254_2026-12-19_race25d/MW_RACE_3D_S4035.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S09/E254_2026-12-19_race25d/MW_RACE_3D_S4035.json` · audit: `renders/megawheel_arena/S09/E254_2026-12-19_race25d/MW_RACE_3D_S4035_audit.md`
- **Season / seri / seed:** S09 / race25d / 4035
- **Tema / narator:** sunset-clear-city / 
- **Durasi:** 35.37 s
- **Tokoh dan hasil:** Level 1: Titan (bigrig) → p3+dodge; Level 2: Rocky (monster) → win; Level 3 (juara): Tilly (taxi) → p4+dragon_ice; Level 4: Nitro (f1) → p2+puddle
- **Status:** UPLOADED_SCHEDULED 2026-12-25T21:00:00Z (approve 2026-12-22)
- **Antrian:** SCHEDULED 2026-12-25T21:00:00Z
- **YouTube:** https://www.youtube.com/shorts/yPuj1mOY8ZQ

## Ep. 255 — `MW_SMASH_3D_S9872`

- **Judul YouTube:** 🎆 New Year: Fire Truck vs Monster Truck vs Sports Car vs Race Car! Who Survives? 💥 #NewYear #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S09/E255_2026-12-19_smash25d/MW_SMASH_3D_S9872.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S09/E255_2026-12-19_smash25d/MW_SMASH_3D_S9872.json` · audit: `renders/megawheel_arena/S09/E255_2026-12-19_smash25d/MW_SMASH_3D_S9872_audit.md`
- **Season / seri / seed:** S09 / smash25d / 9872
- **Tema / narator:** sunset-clear-city / 
- **Durasi:** 36.83 s
- **Tokoh dan hasil:** Level 1: Hydro (firetruck) → win; Level 2: Rocky (monster) → p4+wreck; Level 3 (juara): Zippy (sports) → p3+wreck; Level 4: Nitro (f1) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-12-26T01:00:00Z (approve 2026-12-22)
- **Antrian:** SCHEDULED 2026-12-26T01:00:00Z
- **YouTube:** https://www.youtube.com/shorts/Zs3y4MjVQ50

## Ep. 256 — `MW_PENDULUM_3D_S717`

- **Judul YouTube:** 🎆 New Year: Can Siren the Police Car Survive A Giant Swinging Wrecking Ball? 💥 #NewYear #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S09/E256_2026-12-19_pendulum/MW_PENDULUM_3D_S717.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S09/E256_2026-12-19_pendulum/MW_PENDULUM_3D_S717.json` · audit: `renders/megawheel_arena/S09/E256_2026-12-19_pendulum/MW_PENDULUM_3D_S717_audit.md`
- **Season / seri / seed:** S09 / pendulum / 717
- **Tema / narator:** sunset-clear-city / 
- **Durasi:** 51.08 s
- **Tokoh dan hasil:** Level 1: Siren (police) → smash@obs0; Level 2: Buster (bus) → smash@obs1; Level 3 (juara): Hydro (firetruck) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-26T17:00:00Z (approve 2026-12-22)
- **Antrian:** SCHEDULED 2026-12-26T17:00:00Z
- **YouTube:** https://www.youtube.com/shorts/DsjG0DnXdis

## Ep. 257 — `MW_RACE_3D_S3693`

- **Judul YouTube:** 🎆 New Year: Tilly vs the Oil Slick! Who Wins the Race? 🏁 #NewYear #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S09/E257_2026-12-19_race25d/MW_RACE_3D_S3693.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S09/E257_2026-12-19_race25d/MW_RACE_3D_S3693.json` · audit: `renders/megawheel_arena/S09/E257_2026-12-19_race25d/MW_RACE_3D_S3693_audit.md`
- **Season / seri / seed:** S09 / race25d / 3693
- **Tema / narator:** sunset-rain-mountains / 
- **Durasi:** 34.4 s
- **Tokoh dan hasil:** Level 1: Hydro (firetruck) → p2; Level 2: Grizzly (monster2) → p3+meteor; Level 3 (juara): Tilly (taxi) → p4+oil+dodge; Level 4: Nitro (f1) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-26T21:00:00Z (approve 2026-12-22)
- **Antrian:** SCHEDULED 2026-12-26T21:00:00Z
- **YouTube:** https://www.youtube.com/shorts/BAiYXiT6c3g

## Ep. 258 — `MW_SMASH_3D_S10131`

- **Judul YouTube:** 🎆 New Year: Big Rig vs Monster Truck vs Taxi vs Sports Car! Who Survives? 💥 #NewYear #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S09/E258_2026-12-19_smash25d/MW_SMASH_3D_S10131.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S09/E258_2026-12-19_smash25d/MW_SMASH_3D_S10131.json` · audit: `renders/megawheel_arena/S09/E258_2026-12-19_smash25d/MW_SMASH_3D_S10131_audit.md`
- **Season / seri / seed:** S09 / smash25d / 10131
- **Tema / narator:** sunset-rain-mountains / 
- **Durasi:** 33.87 s
- **Tokoh dan hasil:** Level 1: Titan (bigrig) → win; Level 2: Grizzly (monster2) → p4+wreck; Level 3 (juara): Tilly (taxi) → p3+wreck; Level 4: Zippy (sports) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-12-27T01:00:00Z (approve 2026-12-22)
- **Antrian:** SCHEDULED 2026-12-27T01:00:00Z
- **YouTube:** https://www.youtube.com/shorts/4vkEl10mEOw

## Ep. 259 — `MW_DOMINO_3D_S664`

- **Judul YouTube:** 🎆 New Year: Can Titan Survive Giant Falling Dominoes? 🚗💥 #NewYear #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S09/E259_2026-12-19_domino/MW_DOMINO_3D_S664.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S09/E259_2026-12-19_domino/MW_DOMINO_3D_S664.json` · audit: `renders/megawheel_arena/S09/E259_2026-12-19_domino/MW_DOMINO_3D_S664_audit.md`
- **Season / seri / seed:** S09 / domino / 664
- **Tema / narator:** night-clear-city / 
- **Durasi:** 48.72 s
- **Tokoh dan hasil:** Level 1: Tilly (taxi) → chop@obs0; Level 2: Titan (bigrig) → chop@obs1; Level 3 (juara): Siren (police) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-27T17:00:00Z (approve 2026-12-22)
- **Antrian:** SCHEDULED 2026-12-27T17:00:00Z
- **YouTube:** https://www.youtube.com/shorts/2Jxe3eoHs4s

## Ep. 260 — `MW_RACE_3D_S3699`

- **Judul YouTube:** 🎆 New Year: Tilly Meets Falling Containers! Who Wins the Race? 🏁 #NewYear #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S09/E260_2026-12-19_race25d/MW_RACE_3D_S3699.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S09/E260_2026-12-19_race25d/MW_RACE_3D_S3699.json` · audit: `renders/megawheel_arena/S09/E260_2026-12-19_race25d/MW_RACE_3D_S3699_audit.md`
- **Season / seri / seed:** S09 / race25d / 3699
- **Tema / narator:** sunset-rain-countryside / 
- **Durasi:** 34.33 s
- **Tokoh dan hasil:** Level 1: Hydro (firetruck) → p2; Level 2: Grizzly (monster2) → win; Level 3 (juara): Tilly (taxi) → p3+container; Level 4: Zippy (sports) → p4+ufo+dodge
- **Status:** UPLOADED_SCHEDULED 2026-12-27T21:00:00Z (approve 2026-12-22)
- **Antrian:** SCHEDULED 2026-12-27T21:00:00Z
- **YouTube:** https://www.youtube.com/shorts/HD4hqG2hKg8

## Ep. 261 — `MW_SMASH_3D_S10648`

- **Judul YouTube:** 🎆 New Year: Race Champion Titan Crashes the Smash Arena! 💥 #NewYear #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S09/E261_2026-12-19_smash25d/MW_SMASH_3D_S10648.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S09/E261_2026-12-19_smash25d/MW_SMASH_3D_S10648.json` · audit: `renders/megawheel_arena/S09/E261_2026-12-19_smash25d/MW_SMASH_3D_S10648_audit.md`
- **Season / seri / seed:** S09 / smash25d / 10648
- **Tema / narator:** night-clear-city / 
- **Durasi:** 34.91 s
- **Tokoh dan hasil:** Level 1: Grizzly (monster2) → p4+wreck; Level 2: Siren (police) → p3+wreck; Level 3 (juara): Tilly (taxi) → win; Level 4: Titan (bigrig) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-12-28T01:00:00Z (approve 2026-12-22)
- **Antrian:** SCHEDULED 2026-12-28T01:00:00Z
- **YouTube:** https://www.youtube.com/shorts/kIdDaUg2taw

## Ep. 262 — `MW_BUMPS_3D_S3269`

- **Judul YouTube:** 🎆 New Year: Zippy vs Giant Speed Bumps! Who Makes It? 🚗💥 #NewYear #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S09/E262_2026-12-19_bumps/MW_BUMPS_3D_S3269.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S09/E262_2026-12-19_bumps/MW_BUMPS_3D_S3269.json` · audit: `renders/megawheel_arena/S09/E262_2026-12-19_bumps/MW_BUMPS_3D_S3269_audit.md`
- **Season / seri / seed:** S09 / bumps / 3269
- **Tema / narator:** sunset-clear-beach / 
- **Durasi:** 48.26 s
- **Tokoh dan hasil:** Level 1: Zippy (sports) → flip@obs0; Level 2: Buster (bus) → stuck@obs1; Level 3 (juara): Rocky (monster) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-28T17:00:00Z (approve 2026-12-22)
- **Antrian:** SCHEDULED 2026-12-28T17:00:00Z
- **YouTube:** https://www.youtube.com/shorts/uSby8d6bqMk

## Ep. 263 — `MW_RACE_3D_S3686`

- **Judul YouTube:** 🎆 New Year: Can Buster Survive the Meteors? 🏁 #NewYear #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S09/E263_2026-12-19_race25d/MW_RACE_3D_S3686.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S09/E263_2026-12-19_race25d/MW_RACE_3D_S3686.json` · audit: `renders/megawheel_arena/S09/E263_2026-12-19_race25d/MW_RACE_3D_S3686_audit.md`
- **Season / seri / seed:** S09 / race25d / 3686
- **Tema / narator:** sunset-clear-desert / 
- **Durasi:** 34.87 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → p4+meteor; Level 2: Zippy (sports) → p3+puddle+dodge; Level 3 (juara): Tilly (taxi) → win; Level 4: Grizzly (monster2) → p2
- **Status:** UPLOADED_SCHEDULED 2026-12-28T21:00:00Z (approve 2026-12-22)
- **Antrian:** SCHEDULED 2026-12-28T21:00:00Z
- **YouTube:** https://www.youtube.com/shorts/i1NURCPY-NI

## Ep. 264 — `MW_SMASH_3D_S9873`

- **Judul YouTube:** 🎆 New Year: Monster Truck vs Race Car vs Police Car vs Fire Truck! Who Survives? 💥 #NewYear #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S09/E264_2026-12-19_smash25d/MW_SMASH_3D_S9873.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S09/E264_2026-12-19_smash25d/MW_SMASH_3D_S9873.json` · audit: `renders/megawheel_arena/S09/E264_2026-12-19_smash25d/MW_SMASH_3D_S9873_audit.md`
- **Season / seri / seed:** S09 / smash25d / 9873
- **Tema / narator:** sunset-clear-beach / 
- **Durasi:** 36.83 s
- **Tokoh dan hasil:** Level 1: Rocky (monster) → p4+wreck; Level 2: Nitro (f1) → win; Level 3 (juara): Siren (police) → p3+wreck; Level 4: Hydro (firetruck) → p2+wreck
- **Status:** UPLOADED_SCHEDULED 2026-12-29T01:00:00Z (approve 2026-12-22)
- **Antrian:** SCHEDULED 2026-12-29T01:00:00Z
- **YouTube:** https://www.youtube.com/shorts/Ye4HkeJPd_Y

## Ep. 265 — `MW_SPLASH_3D_S3281`

- **Judul YouTube:** 🎆 New Year: The Splash Zone: Can Nitro Make It? 🚗💥 #NewYear #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S09/E265_2026-12-19_splash/MW_SPLASH_3D_S3281.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S09/E265_2026-12-19_splash/MW_SPLASH_3D_S3281.json` · audit: `renders/megawheel_arena/S09/E265_2026-12-19_splash/MW_SPLASH_3D_S3281_audit.md`
- **Season / seri / seed:** S09 / splash / 3281
- **Tema / narator:** night-clear-desert / 
- **Durasi:** 47.45 s
- **Tokoh dan hasil:** Level 1: Nitro (f1) → crash@obs0; Level 2: Sprinkles (icecream) → rollback@obs1; Level 3 (juara): Buster (bus) → win
- **Status:** UPLOADED_SCHEDULED 2026-12-29T17:00:00Z (approve 2026-12-22)
- **Antrian:** SCHEDULED 2026-12-29T17:00:00Z
- **YouTube:** https://www.youtube.com/shorts/sjbOJuXTz2c

## Ep. 266 — `MW_RACE_3D_S3818`

- **Judul YouTube:** 🎆 New Year: Can Rocky Survive the Wall? 🏁 #NewYear #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S09/E266_2026-12-19_race25d/MW_RACE_3D_S3818.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S09/E266_2026-12-19_race25d/MW_RACE_3D_S3818.json` · audit: `renders/megawheel_arena/S09/E266_2026-12-19_race25d/MW_RACE_3D_S3818_audit.md`
- **Season / seri / seed:** S09 / race25d / 3818
- **Tema / narator:** sunset-rain-beach / 
- **Durasi:** 32.77 s
- **Tokoh dan hasil:** Level 1: Titan (bigrig) → p3+dodge; Level 2: Siren (police) → p2+ramp; Level 3 (juara): Zippy (sports) → win; Level 4: Rocky (monster) → p4+wall
- **Status:** UPLOADED_SCHEDULED 2026-12-29T21:00:00Z (approve 2026-12-22)
- **Antrian:** SCHEDULED 2026-12-29T21:00:00Z
- **YouTube:** https://www.youtube.com/shorts/WL7YWExejH4

## Ep. 267 — `MW_SMASH_3D_S10153`

- **Judul YouTube:** 🎆 New Year: Guest Star Rocky Joins the Smash Arena! Who Survives? 💥 #NewYear #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S09/E267_2026-12-19_smash25d/MW_SMASH_3D_S10153.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S09/E267_2026-12-19_smash25d/MW_SMASH_3D_S10153.json` · audit: `renders/megawheel_arena/S09/E267_2026-12-19_smash25d/MW_SMASH_3D_S10153_audit.md`
- **Season / seri / seed:** S09 / smash25d / 10153
- **Tema / narator:** sunset-rain-beach / 
- **Durasi:** 33.73 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → p4+wreck; Level 2: Zippy (sports) → p3+wreck; Level 3 (juara): Siren (police) → p2+wreck; Level 4: Rocky (monster) → win
- **Status:** UPLOADED_PRIVATE (approve 2026-12-22)
- **Antrian:** HELD 2026-12-30T01:00:00Z
- **YouTube:** https://www.youtube.com/shorts/0c5hM4kt6Wo

## Ep. 268 — `MW_PENDULUM_3D_S813`

- **Judul YouTube:** 🎆 New Year: Can Tilly the Taxi Survive A Giant Swinging Wrecking Ball? 💥 #NewYear #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S09/E268_2026-12-19_pendulum/MW_PENDULUM_3D_S813.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S09/E268_2026-12-19_pendulum/MW_PENDULUM_3D_S813.json` · audit: `renders/megawheel_arena/S09/E268_2026-12-19_pendulum/MW_PENDULUM_3D_S813_audit.md`
- **Season / seri / seed:** S09 / pendulum / 813
- **Tema / narator:** sunset-clear-city / 
- **Durasi:** 49.26 s
- **Tokoh dan hasil:** Level 1: Tilly (taxi) → smash@obs0; Level 2: Titan (bigrig) → smash@obs1; Level 3 (juara): Sprinkles (icecream) → win
- **Status:** UPLOADED_PRIVATE (approve 2026-12-22)
- **Antrian:** HELD 2026-12-30T17:00:00Z
- **YouTube:** https://www.youtube.com/shorts/dIcaHiFk-Ak

## Ep. 269 — `MW_RACE_3D_S3768`

- **Judul YouTube:** 🎆 New Year: Rocky Meets Falling Containers! Who Wins the Race? 🏁 #NewYear #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S09/E269_2026-12-19_race25d/MW_RACE_3D_S3768.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S09/E269_2026-12-19_race25d/MW_RACE_3D_S3768.json` · audit: `renders/megawheel_arena/S09/E269_2026-12-19_race25d/MW_RACE_3D_S3768_audit.md`
- **Season / seri / seed:** S09 / race25d / 3768
- **Tema / narator:** sunset-clear-mountains / 
- **Durasi:** 33.8 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → p2; Level 2: Rocky (monster) → p3+container; Level 3 (juara): Siren (police) → win; Level 4: Nitro (f1) → p4+ufo+dodge
- **Status:** UPLOADED_PRIVATE (approve 2026-12-22)
- **Antrian:** HELD 2026-12-30T21:00:00Z
- **YouTube:** https://www.youtube.com/shorts/b2c5aeRqJ_k

## Ep. 270 — `MW_SMASH_3D_S10047`

- **Judul YouTube:** 🎆 New Year: Fire Truck vs Monster Truck vs Race Car vs Police Car! Who Survives? 💥 #NewYear #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S09/E270_2026-12-19_smash25d/MW_SMASH_3D_S10047.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S09/E270_2026-12-19_smash25d/MW_SMASH_3D_S10047.json` · audit: `renders/megawheel_arena/S09/E270_2026-12-19_smash25d/MW_SMASH_3D_S10047_audit.md`
- **Season / seri / seed:** S09 / smash25d / 10047
- **Tema / narator:** night-clear-mountains / 
- **Durasi:** 36.87 s
- **Tokoh dan hasil:** Level 1: Hydro (firetruck) → p4+wreck; Level 2: Grizzly (monster2) → win; Level 3 (juara): Nitro (f1) → p3+wreck; Level 4: Siren (police) → p2+wreck
- **Status:** UPLOADED_PRIVATE (approve 2026-12-22)
- **Antrian:** HELD 2026-12-31T01:00:00Z
- **YouTube:** https://www.youtube.com/shorts/AakzAI_aW5o

## Ep. 271 — `MW_DOMINO_3D_S748`

- **Judul YouTube:** 🎆 New Year: Will Siren Make It Past Giant Falling Dominoes? 🚗💥 #NewYear #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S10/E271_2026-12-19_domino/MW_DOMINO_3D_S748.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S10/E271_2026-12-19_domino/MW_DOMINO_3D_S748.json` · audit: `renders/megawheel_arena/S10/E271_2026-12-19_domino/MW_DOMINO_3D_S748_audit.md`
- **Season / seri / seed:** S10 / domino / 748
- **Tema / narator:** night-clear-city / 
- **Durasi:** 47.61 s
- **Tokoh dan hasil:** Level 1: Siren (police) → chop@obs0; Level 2: Hydro (firetruck) → chop@obs1; Level 3 (juara): Zippy (sports) → win
- **Status:** UPLOADED_PRIVATE (approve 2026-12-22)
- **Antrian:** HELD 2026-12-31T17:00:00Z
- **YouTube:** https://www.youtube.com/shorts/tmKwd8OikfY

## Ep. 272 — `MW_RACE_3D_S3831`

- **Judul YouTube:** 🎆 New Year: Can Siren Survive the Ice Dragon? 🏁 #NewYear #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S10/E272_2026-12-19_race25d/MW_RACE_3D_S3831.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S10/E272_2026-12-19_race25d/MW_RACE_3D_S3831.json` · audit: `renders/megawheel_arena/S10/E272_2026-12-19_race25d/MW_RACE_3D_S3831_audit.md`
- **Season / seri / seed:** S10 / race25d / 3831
- **Tema / narator:** night-snow-city / 
- **Durasi:** 33.47 s
- **Tokoh dan hasil:** Level 1: Hydro (firetruck) → p2+dodge; Level 2: Rocky (monster) → p4+ufo; Level 3 (juara): Nitro (f1) → win; Level 4: Siren (police) → p3+dragon_ice
- **Status:** UPLOADED_PRIVATE (approve 2026-12-22)
- **Antrian:** HELD 2026-12-31T21:00:00Z
- **YouTube:** https://www.youtube.com/shorts/6Ny_-AuAhIs

## Ep. 273 — `MW_SMASH_3D_S11185`

- **Judul YouTube:** 🎆 New Year: School Bus vs Monster Truck vs Taxi vs Sports Car! Who Survives? 💥 #NewYear #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S10/E273_2026-12-19_smash25d/MW_SMASH_3D_S11185.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S10/E273_2026-12-19_smash25d/MW_SMASH_3D_S11185.json` · audit: `renders/megawheel_arena/S10/E273_2026-12-19_smash25d/MW_SMASH_3D_S11185_audit.md`
- **Season / seri / seed:** S10 / smash25d / 11185
- **Tema / narator:** sunset-snow-countryside / 
- **Durasi:** 36.07 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → win; Level 2: Rocky (monster) → p4+wreck; Level 3 (juara): Tilly (taxi) → p3+wreck; Level 4: Zippy (sports) → p2+wreck
- **Status:** UPLOADED_PRIVATE (approve 2026-12-22)
- **Antrian:** HELD 2027-01-01T01:00:00Z
- **YouTube:** https://www.youtube.com/shorts/t_72lbe4jbk

## Ep. 274 — `MW_STORY_3D_S2512`

- **Judul YouTube:** Why Won't This Police Car Stop Chasing Him? #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S10/E274_2026-12-25_story3d/MW_STORY_3D_S2512.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S10/E274_2026-12-25_story3d/MW_STORY_3D_S2512.json` · audit: `renders/megawheel_arena/S10/E274_2026-12-25_story3d/MW_STORY_3D_S2512_audit.md`
- **Season / seri / seed:** S10 / story3d / 2512
- **Tema / narator:** morning-clear-countryside / 
- **Durasi:** 26.1 s
- **Tokoh dan hasil:** Level 1: Zippy (sports) → ; Level 2: Siren (police) → 
- **Status:** UPLOADED_SCHEDULED 2026-12-26T19:00:00Z (approve 2026-12-25)
- **Antrian:** SCHEDULED 2026-12-26T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/985stcV0PZc

## Ep. 275 — `MW_STORY_3D_S3106`

- **Judul YouTube:** What's Ticking Inside This Gift? #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S10/E275_2026-12-27_story3d/MW_STORY_3D_S3106.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S10/E275_2026-12-27_story3d/MW_STORY_3D_S3106.json` · audit: `renders/megawheel_arena/S10/E275_2026-12-27_story3d/MW_STORY_3D_S3106_audit.md`
- **Season / seri / seed:** S10 / story3d / 3106
- **Tema / narator:** noon-clear-city / 
- **Durasi:** 22.3 s
- **Tokoh dan hasil:** Level 1: Tilly (taxi) → ; Level 2: Siren (police) → ; Level 3 (juara): Zippy (sports) → ; Level 4: Buster (bus) → 
- **Status:** UPLOADED_SCHEDULED 2026-12-30T19:00:00Z (approve 2026-12-27)
- **Antrian:** SCHEDULED 2026-12-30T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/1OmQWTplmWI

## Ep. 276 — `MW_STORY_3D_S3120`

- **Judul YouTube:** Wait... Who Is Driving This Car? #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S10/E276_2026-12-27_story3d/MW_STORY_3D_S3120.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S10/E276_2026-12-27_story3d/MW_STORY_3D_S3120.json` · audit: `renders/megawheel_arena/S10/E276_2026-12-27_story3d/MW_STORY_3D_S3120_audit.md`
- **Season / seri / seed:** S10 / story3d / 3120
- **Tema / narator:** sunset-clear-beach / 
- **Durasi:** 20.63 s
- **Tokoh dan hasil:** Level 1: Zippy (sports) → ; Level 2: Tilly (taxi) → ; Level 3 (juara): Siren (police) → ; Level 4: Buster (bus) → 
- **Status:** UPLOADED_SCHEDULED 2026-12-31T19:00:00Z (approve 2026-12-27)
- **Antrian:** SCHEDULED 2026-12-31T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/pfJAgRL51hM

## Ep. 277 — `MW_STORY_3D_S3103`

- **Judul YouTube:** Something Is Following The Taxi #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S10/E277_2026-12-27_story3d/MW_STORY_3D_S3103.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S10/E277_2026-12-27_story3d/MW_STORY_3D_S3103.json` · audit: `renders/megawheel_arena/S10/E277_2026-12-27_story3d/MW_STORY_3D_S3103_audit.md`
- **Season / seri / seed:** S10 / story3d / 3103
- **Tema / narator:** night-clear-countryside / 
- **Durasi:** 20.6 s
- **Tokoh dan hasil:** Level 1: Tilly (taxi) → ; Level 2: Sprinkles (icecream) → ; Level 3 (juara): Rocky (monster) → 
- **Status:** UPLOADED_SCHEDULED 2027-01-01T19:00:00Z (approve 2026-12-27)
- **Antrian:** SCHEDULED 2027-01-01T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/RKgIS4V2JHw

## Ep. 278 — `MW_STORY_3D_S3102`

- **Judul YouTube:** This Box Is Not A Box #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S10/E278_2026-12-27_story3d/MW_STORY_3D_S3102.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S10/E278_2026-12-27_story3d/MW_STORY_3D_S3102.json` · audit: `renders/megawheel_arena/S10/E278_2026-12-27_story3d/MW_STORY_3D_S3102_audit.md`
- **Season / seri / seed:** S10 / story3d / 3102
- **Tema / narator:** noon-clear-city / 
- **Durasi:** 21.0 s
- **Tokoh dan hasil:** Level 1: Zippy (sports) → ; Level 2: Siren (police) → 
- **Status:** UPLOADED_SCHEDULED 2027-01-02T19:00:00Z (approve 2026-12-27)
- **Antrian:** SCHEDULED 2027-01-02T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/YnEf6PIbZf8

## Ep. 279 — `MW_STORY_3D_S3107`

- **Judul YouTube:** Why Is This Monster Truck So Slow? #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S10/E279_2026-12-27_story3d/MW_STORY_3D_S3107.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S10/E279_2026-12-27_story3d/MW_STORY_3D_S3107.json` · audit: `renders/megawheel_arena/S10/E279_2026-12-27_story3d/MW_STORY_3D_S3107_audit.md`
- **Season / seri / seed:** S10 / story3d / 3107
- **Tema / narator:** morning-clear-mountains / 
- **Durasi:** 23.7 s
- **Tokoh dan hasil:** Level 1: Rocky (monster) → ; Level 2: Zippy (sports) → 
- **Status:** UPLOADED_SCHEDULED 2027-01-03T19:00:00Z (approve 2026-12-27)
- **Antrian:** SCHEDULED 2027-01-03T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/LwtBWV_zCJg

## Ep. 280 — `MW_STORY_3D_S3112`

- **Judul YouTube:** How Did The Fastest Car Lose? #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S10/E280_2026-12-27_story3d/MW_STORY_3D_S3112.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S10/E280_2026-12-27_story3d/MW_STORY_3D_S3112.json` · audit: `renders/megawheel_arena/S10/E280_2026-12-27_story3d/MW_STORY_3D_S3112_audit.md`
- **Season / seri / seed:** S10 / story3d / 3112
- **Tema / narator:** noon-clear-countryside / 
- **Durasi:** 22.83 s
- **Tokoh dan hasil:** Level 1: Nitro (f1) → ; Level 2: Sprinkles (icecream) → 
- **Status:** UPLOADED_SCHEDULED 2027-01-04T19:00:00Z (approve 2026-12-27)
- **Antrian:** SCHEDULED 2027-01-04T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/RS5fYLfC3LE

## Ep. 281 — `MW_STORY_3D_S3105`

- **Judul YouTube:** Can A School Bus Outrun This Rock? #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S10/E281_2026-12-27_story3d/MW_STORY_3D_S3105.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S10/E281_2026-12-27_story3d/MW_STORY_3D_S3105.json` · audit: `renders/megawheel_arena/S10/E281_2026-12-27_story3d/MW_STORY_3D_S3105_audit.md`
- **Season / seri / seed:** S10 / story3d / 3105
- **Tema / narator:** noon-clear-beach / 
- **Durasi:** 20.6 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → ; Level 2: Zippy (sports) → ; Level 3 (juara): Rocky (monster) → 
- **Status:** UPLOADED_SCHEDULED 2027-01-05T19:00:00Z (approve 2026-12-27)
- **Antrian:** SCHEDULED 2027-01-05T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/NHTuEsP6dQQ

## Ep. 282 — `MW_STORY_3D_S3104`

- **Judul YouTube:** He's Stuck In The Same 5 Seconds #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S10/E282_2026-12-27_story3d/MW_STORY_3D_S3104.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S10/E282_2026-12-27_story3d/MW_STORY_3D_S3104.json` · audit: `renders/megawheel_arena/S10/E282_2026-12-27_story3d/MW_STORY_3D_S3104_audit.md`
- **Season / seri / seed:** S10 / story3d / 3104
- **Tema / narator:** noon-clear-desert / 
- **Durasi:** 23.43 s
- **Tokoh dan hasil:** Level 1: Nitro (f1) → 
- **Status:** UPLOADED_SCHEDULED 2027-01-06T19:00:00Z (approve 2026-12-27)
- **Antrian:** SCHEDULED 2027-01-06T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/pFBgGi85dKk

## Ep. 283 — `MW_STORY_3D_S3116`

- **Judul YouTube:** One Bite And She Couldn't Stop Growing #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S10/E283_2026-12-27_story3d/MW_STORY_3D_S3116.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S10/E283_2026-12-27_story3d/MW_STORY_3D_S3116.json` · audit: `renders/megawheel_arena/S10/E283_2026-12-27_story3d/MW_STORY_3D_S3116_audit.md`
- **Season / seri / seed:** S10 / story3d / 3116
- **Tema / narator:** noon-clear-mountains / 
- **Durasi:** 20.4 s
- **Tokoh dan hasil:** Level 1: Tilly (taxi) → ; Level 2: Siren (police) → 
- **Status:** UPLOADED_SCHEDULED 2027-01-07T19:00:00Z (approve 2026-12-27)
- **Antrian:** SCHEDULED 2027-01-07T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/-IcXYaiWz0w

## Ep. 284 — `MW_STORY_3D_S3115`

- **Judul YouTube:** How Long Has This Light Been Red? #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S10/E284_2026-12-27_story3d/MW_STORY_3D_S3115.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S10/E284_2026-12-27_story3d/MW_STORY_3D_S3115.json` · audit: `renders/megawheel_arena/S10/E284_2026-12-27_story3d/MW_STORY_3D_S3115_audit.md`
- **Season / seri / seed:** S10 / story3d / 3115
- **Tema / narator:** noon-clear-city / 
- **Durasi:** 20.6 s
- **Tokoh dan hasil:** Level 1: Zippy (sports) → ; Level 2: Buster (bus) → ; Level 3 (juara): Nitro (f1) → 
- **Status:** UPLOADED_SCHEDULED 2027-01-08T19:00:00Z (approve 2026-12-27)
- **Antrian:** SCHEDULED 2027-01-08T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/ZGTVc6luaUs

## Ep. 285 — `MW_STORY_3D_S3118`

- **Judul YouTube:** Can She Deliver This Pizza In 15 Seconds? #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S10/E285_2026-12-27_story3d/MW_STORY_3D_S3118.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S10/E285_2026-12-27_story3d/MW_STORY_3D_S3118.json` · audit: `renders/megawheel_arena/S10/E285_2026-12-27_story3d/MW_STORY_3D_S3118_audit.md`
- **Season / seri / seed:** S10 / story3d / 3118
- **Tema / narator:** sunset-clear-city / 
- **Durasi:** 19.6 s
- **Tokoh dan hasil:** Level 1: Tilly (taxi) → ; Level 2: Rocky (monster) → 
- **Status:** UPLOADED_SCHEDULED 2027-01-09T19:00:00Z (approve 2026-12-27)
- **Antrian:** SCHEDULED 2027-01-09T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/MsIMPQTbQiw

## Ep. 286 — `MW_STORY_3D_S3111`

- **Judul YouTube:** This Snowman Moves When You Look Away #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S10/E286_2026-12-27_story3d/MW_STORY_3D_S3111.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S10/E286_2026-12-27_story3d/MW_STORY_3D_S3111.json` · audit: `renders/megawheel_arena/S10/E286_2026-12-27_story3d/MW_STORY_3D_S3111_audit.md`
- **Season / seri / seed:** S10 / story3d / 3111
- **Tema / narator:** sunset-snow-countryside / 
- **Durasi:** 21.4 s
- **Tokoh dan hasil:** Level 1: Sprinkles (icecream) → 
- **Status:** UPLOADED_SCHEDULED 2027-01-10T19:00:00Z (approve 2026-12-27)
- **Antrian:** SCHEDULED 2027-01-10T19:00:00Z
- **YouTube:** https://www.youtube.com/shorts/_cRDQ9odjRA

## Ep. 287 — `MW_STORY_3D_S3119`

- **Judul YouTube:** One Of These 3 Gifts Is A Trap #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S10/E287_2026-12-27_story3d/MW_STORY_3D_S3119.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S10/E287_2026-12-27_story3d/MW_STORY_3D_S3119.json` · audit: `renders/megawheel_arena/S10/E287_2026-12-27_story3d/MW_STORY_3D_S3119_audit.md`
- **Season / seri / seed:** S10 / story3d / 3119
- **Tema / narator:** noon-clear-countryside / 
- **Durasi:** 20.63 s
- **Tokoh dan hasil:** Level 1: Siren (police) → ; Level 2: Zippy (sports) → ; Level 3 (juara): Nitro (f1) → ; Level 4: Buster (bus) → 
- **Status:** APPROVED (approve 2026-12-27)
- **Antrian:** QUEUED 2027-01-11T19:00:00Z
- **YouTube:** belum diupload

## Ep. 288 — `MW_STORY_3D_S3113`

- **Judul YouTube:** 2 Cars. 1 Parking Spot. #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S10/E288_2026-12-27_story3d/MW_STORY_3D_S3113.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S10/E288_2026-12-27_story3d/MW_STORY_3D_S3113.json` · audit: `renders/megawheel_arena/S10/E288_2026-12-27_story3d/MW_STORY_3D_S3113_audit.md`
- **Season / seri / seed:** S10 / story3d / 3113
- **Tema / narator:** sunset-clear-desert / 
- **Durasi:** 20.4 s
- **Tokoh dan hasil:** Level 1: Rocky (monster) → ; Level 2: Nitro (f1) → ; Level 3 (juara): Tilly (taxi) → 
- **Status:** APPROVED (approve 2026-12-27)
- **Antrian:** QUEUED 2027-01-12T19:00:00Z
- **YouTube:** belum diupload

## Ep. 289 — `MW_STORY_3D_S3110`

- **Judul YouTube:** Why Did The UFO Take This Car? #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S10/E289_2026-12-27_story3d/MW_STORY_3D_S3110.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S10/E289_2026-12-27_story3d/MW_STORY_3D_S3110.json` · audit: `renders/megawheel_arena/S10/E289_2026-12-27_story3d/MW_STORY_3D_S3110_audit.md`
- **Season / seri / seed:** S10 / story3d / 3110
- **Tema / narator:** night-clear-desert / 
- **Durasi:** 21.6 s
- **Tokoh dan hasil:** Level 1: Zippy (sports) → ; Level 2: Siren (police) → 
- **Status:** APPROVED (approve 2026-12-27)
- **Antrian:** QUEUED 2027-01-13T19:00:00Z
- **YouTube:** belum diupload

## Ep. 290 — `MW_STORY_3D_S3101`

- **Judul YouTube:** Why Did Every Car Stop Here? #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S10/E290_2026-12-27_story3d/MW_STORY_3D_S3101.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S10/E290_2026-12-27_story3d/MW_STORY_3D_S3101.json` · audit: `renders/megawheel_arena/S10/E290_2026-12-27_story3d/MW_STORY_3D_S3101_audit.md`
- **Season / seri / seed:** S10 / story3d / 3101
- **Tema / narator:** morning-clear-countryside / 
- **Durasi:** 18.8 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → ; Level 2: Zippy (sports) → ; Level 3 (juara): Tilly (taxi) → ; Level 4: Nitro (f1) → 
- **Status:** APPROVED (approve 2026-12-27)
- **Antrian:** QUEUED 2027-01-14T19:00:00Z
- **YouTube:** belum diupload

## Ep. 291 — `MW_STORY_3D_S3108`

- **Judul YouTube:** He Was Told NOT To Press It #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S10/E291_2026-12-27_story3d/MW_STORY_3D_S3108.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S10/E291_2026-12-27_story3d/MW_STORY_3D_S3108.json` · audit: `renders/megawheel_arena/S10/E291_2026-12-27_story3d/MW_STORY_3D_S3108_audit.md`
- **Season / seri / seed:** S10 / story3d / 3108
- **Tema / narator:** noon-clear-beach / 
- **Durasi:** 21.63 s
- **Tokoh dan hasil:** Level 1: Zippy (sports) → ; Level 2: Hydro (firetruck) → ; Level 3 (juara): Nitro (f1) → 
- **Status:** APPROVED (approve 2026-12-27)
- **Antrian:** QUEUED 2027-01-15T19:00:00Z
- **YouTube:** belum diupload

## Ep. 292 — `MW_STORY_3D_S3109`

- **Judul YouTube:** Who Ate The Last Donut? #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S10/E292_2026-12-27_story3d/MW_STORY_3D_S3109.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S10/E292_2026-12-27_story3d/MW_STORY_3D_S3109.json` · audit: `renders/megawheel_arena/S10/E292_2026-12-27_story3d/MW_STORY_3D_S3109_audit.md`
- **Season / seri / seed:** S10 / story3d / 3109
- **Tema / narator:** morning-clear-city / 
- **Durasi:** 20.4 s
- **Tokoh dan hasil:** Level 1: Siren (police) → ; Level 2: Tilly (taxi) → ; Level 3 (juara): Buster (bus) → ; Level 4: Zippy (sports) → 
- **Status:** APPROVED (approve 2026-12-27)
- **Antrian:** QUEUED 2027-01-16T19:00:00Z
- **YouTube:** belum diupload

## Ep. 293 — `MW_STORY_3D_S3121`

- **Judul YouTube:** Can You Find The Police Car? #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S10/E293_2026-12-27_story3d/MW_STORY_3D_S3121.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S10/E293_2026-12-27_story3d/MW_STORY_3D_S3121.json` · audit: `renders/megawheel_arena/S10/E293_2026-12-27_story3d/MW_STORY_3D_S3121_audit.md`
- **Season / seri / seed:** S10 / story3d / 3121
- **Tema / narator:** morning-clear-countryside / 
- **Durasi:** 21.4 s
- **Tokoh dan hasil:** Level 1: Zippy (sports) → ; Level 2: Siren (police) → ; Level 3 (juara): Nitro (f1) → ; Level 4: Buster (bus) → ; Level 5: Tilly (taxi) → 
- **Status:** APPROVED (approve 2026-12-27)
- **Antrian:** QUEUED 2027-01-17T19:00:00Z
- **YouTube:** belum diupload

## Ep. 294 — `MW_STORY_3D_S3117`

- **Judul YouTube:** Never Splash A Fire Truck #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S10/E294_2026-12-27_story3d/MW_STORY_3D_S3117.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S10/E294_2026-12-27_story3d/MW_STORY_3D_S3117.json` · audit: `renders/megawheel_arena/S10/E294_2026-12-27_story3d/MW_STORY_3D_S3117_audit.md`
- **Season / seri / seed:** S10 / story3d / 3117
- **Tema / narator:** morning-clear-city / 
- **Durasi:** 21.6 s
- **Tokoh dan hasil:** Level 1: Zippy (sports) → ; Level 2: Hydro (firetruck) → ; Level 3 (juara): Buster (bus) → 
- **Status:** APPROVED (approve 2026-12-27)
- **Antrian:** QUEUED 2027-01-18T19:00:00Z
- **YouTube:** belum diupload

## Ep. 295 — `MW_STORY_3D_S3114`

- **Judul YouTube:** Whoever Wears This Crown Gets Crushed #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S10/E295_2026-12-27_story3d/MW_STORY_3D_S3114.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S10/E295_2026-12-27_story3d/MW_STORY_3D_S3114.json` · audit: `renders/megawheel_arena/S10/E295_2026-12-27_story3d/MW_STORY_3D_S3114_audit.md`
- **Season / seri / seed:** S10 / story3d / 3114
- **Tema / narator:** sunset-clear-mountains / 
- **Durasi:** 21.43 s
- **Tokoh dan hasil:** Level 1: Nitro (f1) → ; Level 2: Zippy (sports) → ; Level 3 (juara): Buster (bus) → 
- **Status:** APPROVED (approve 2026-12-27)
- **Antrian:** QUEUED 2027-01-19T19:00:00Z
- **YouTube:** belum diupload

## Ep. 296 — `MW_STORY_3D_S3201`

- **Judul YouTube:** Who Stole The Police Car's Siren? #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S10/E296_2026-12-29_story3d/MW_STORY_3D_S3201.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S10/E296_2026-12-29_story3d/MW_STORY_3D_S3201.json` · audit: `renders/megawheel_arena/S10/E296_2026-12-29_story3d/MW_STORY_3D_S3201_audit.md`
- **Season / seri / seed:** S10 / story3d / 3201
- **Tema / narator:** noon-clear-city / 
- **Durasi:** 20.4 s
- **Tokoh dan hasil:** Level 1: Siren (police) → ; Level 2: Zippy (sports) → ; Level 3 (juara): Tilly (taxi) → ; Level 4: Buster (bus) → 
- **Status:** APPROVED (approve 2026-12-29)
- **Antrian:** QUEUED 2027-01-20T19:00:00Z
- **YouTube:** belum diupload

## Ep. 297 — `MW_STORY_3D_S3202`

- **Judul YouTube:** Why Won't This Duck Get Off His Roof? #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S10/E297_2026-12-29_story3d/MW_STORY_3D_S3202.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S10/E297_2026-12-29_story3d/MW_STORY_3D_S3202.json` · audit: `renders/megawheel_arena/S10/E297_2026-12-29_story3d/MW_STORY_3D_S3202_audit.md`
- **Season / seri / seed:** S10 / story3d / 3202
- **Tema / narator:** morning-clear-mountains / 
- **Durasi:** 20.9 s
- **Tokoh dan hasil:** Level 1: Nitro (f1) → ; Level 2: Zippy (sports) → 
- **Status:** APPROVED (approve 2026-12-29)
- **Antrian:** QUEUED 2027-01-21T19:00:00Z
- **YouTube:** belum diupload

## Ep. 298 — `MW_STORY_3D_S3203`

- **Judul YouTube:** She Has 10 Seconds To Cross #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S10/E298_2026-12-29_story3d/MW_STORY_3D_S3203.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S10/E298_2026-12-29_story3d/MW_STORY_3D_S3203.json` · audit: `renders/megawheel_arena/S10/E298_2026-12-29_story3d/MW_STORY_3D_S3203_audit.md`
- **Season / seri / seed:** S10 / story3d / 3203
- **Tema / narator:** noon-clear-desert / 
- **Durasi:** 19.9 s
- **Tokoh dan hasil:** Level 1: Tilly (taxi) → ; Level 2: Hydro (firetruck) → 
- **Status:** APPROVED (approve 2026-12-29)
- **Antrian:** QUEUED 2027-01-22T19:00:00Z
- **YouTube:** belum diupload

## Ep. 299 — `MW_STORY_3D_S3204`

- **Judul YouTube:** This Car Can Only Drive Backwards #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S10/E299_2026-12-29_story3d/MW_STORY_3D_S3204.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S10/E299_2026-12-29_story3d/MW_STORY_3D_S3204.json` · audit: `renders/megawheel_arena/S10/E299_2026-12-29_story3d/MW_STORY_3D_S3204_audit.md`
- **Season / seri / seed:** S10 / story3d / 3204
- **Tema / narator:** noon-clear-countryside / 
- **Durasi:** 20.4 s
- **Tokoh dan hasil:** Level 1: Zippy (sports) → ; Level 2: Nitro (f1) → ; Level 3 (juara): Siren (police) → 
- **Status:** APPROVED (approve 2026-12-29)
- **Antrian:** QUEUED 2027-01-23T19:00:00Z
- **YouTube:** belum diupload

## Ep. 300 — `MW_STORY_3D_S3205`

- **Judul YouTube:** Who Keeps Stealing The Cones? #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S10/E300_2026-12-29_story3d/MW_STORY_3D_S3205.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S10/E300_2026-12-29_story3d/MW_STORY_3D_S3205.json` · audit: `renders/megawheel_arena/S10/E300_2026-12-29_story3d/MW_STORY_3D_S3205_audit.md`
- **Season / seri / seed:** S10 / story3d / 3205
- **Tema / narator:** noon-clear-city / 
- **Durasi:** 21.2 s
- **Tokoh dan hasil:** Level 1: Hydro (firetruck) → ; Level 2: Tilly (taxi) → 
- **Status:** APPROVED (approve 2026-12-29)
- **Antrian:** QUEUED 2027-01-24T19:00:00Z
- **YouTube:** belum diupload

## Ep. 301 — `MW_STORY_3D_S3206`

- **Judul YouTube:** Don't Wake The Monster Truck #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S11/E301_2026-12-29_story3d/MW_STORY_3D_S3206.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S11/E301_2026-12-29_story3d/MW_STORY_3D_S3206.json` · audit: `renders/megawheel_arena/S11/E301_2026-12-29_story3d/MW_STORY_3D_S3206_audit.md`
- **Season / seri / seed:** S11 / story3d / 3206
- **Tema / narator:** morning-clear-countryside / 
- **Durasi:** 21.8 s
- **Tokoh dan hasil:** Level 1: Rocky (monster) → ; Level 2: Zippy (sports) → ; Level 3 (juara): Nitro (f1) → ; Level 4: Buster (bus) → 
- **Status:** APPROVED (approve 2026-12-29)
- **Antrian:** QUEUED 2027-01-25T19:00:00Z
- **YouTube:** belum diupload

## Ep. 302 — `MW_STORY_3D_S3207`

- **Judul YouTube:** Two Monster Trucks. One Is Fake. #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S11/E302_2026-12-29_story3d/MW_STORY_3D_S3207.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S11/E302_2026-12-29_story3d/MW_STORY_3D_S3207.json` · audit: `renders/megawheel_arena/S11/E302_2026-12-29_story3d/MW_STORY_3D_S3207_audit.md`
- **Season / seri / seed:** S11 / story3d / 3207
- **Tema / narator:** noon-clear-beach / 
- **Durasi:** 20.8 s
- **Tokoh dan hasil:** Level 1: Rocky (monster) → ; Level 2: Grizzly (monster2) → ; Level 3 (juara): Zippy (sports) → ; Level 4: Siren (police) → 
- **Status:** APPROVED (approve 2026-12-29)
- **Antrian:** QUEUED 2027-01-26T19:00:00Z
- **YouTube:** belum diupload

## Ep. 303 — `MW_STORY_3D_S3208`

- **Judul YouTube:** Nobody Comes Back From This Shortcut #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S11/E303_2026-12-29_story3d/MW_STORY_3D_S3208.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S11/E303_2026-12-29_story3d/MW_STORY_3D_S3208.json` · audit: `renders/megawheel_arena/S11/E303_2026-12-29_story3d/MW_STORY_3D_S3208_audit.md`
- **Season / seri / seed:** S11 / story3d / 3208
- **Tema / narator:** night-clear-countryside / 
- **Durasi:** 21.0 s
- **Tokoh dan hasil:** Level 1: Tilly (taxi) → ; Level 2: Siren (police) → ; Level 3 (juara): Zippy (sports) → ; Level 4: Sprinkles (icecream) → ; Level 5: Nitro (f1) → 
- **Status:** APPROVED (approve 2026-12-29)
- **Antrian:** QUEUED 2027-01-27T19:00:00Z
- **YouTube:** belum diupload

## Ep. 304 — `MW_STORY_3D_S3209`

- **Judul YouTube:** He Has To Say Yes To Everything #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S11/E304_2026-12-29_story3d/MW_STORY_3D_S3209.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S11/E304_2026-12-29_story3d/MW_STORY_3D_S3209.json` · audit: `renders/megawheel_arena/S11/E304_2026-12-29_story3d/MW_STORY_3D_S3209_audit.md`
- **Season / seri / seed:** S11 / story3d / 3209
- **Tema / narator:** morning-clear-city / 
- **Durasi:** 22.6 s
- **Tokoh dan hasil:** Level 1: Buster (bus) → ; Level 2: Zippy (sports) → ; Level 3 (juara): Tilly (taxi) → ; Level 4: Nitro (f1) → ; Level 5: Hydro (firetruck) → 
- **Status:** APPROVED (approve 2026-12-29)
- **Antrian:** QUEUED 2027-01-28T19:00:00Z
- **YouTube:** belum diupload

## Ep. 305 — `MW_STORY_3D_S3210`

- **Judul YouTube:** Why Is Everyone Running From This Egg? #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S11/E305_2026-12-29_story3d/MW_STORY_3D_S3210.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S11/E305_2026-12-29_story3d/MW_STORY_3D_S3210.json` · audit: `renders/megawheel_arena/S11/E305_2026-12-29_story3d/MW_STORY_3D_S3210_audit.md`
- **Season / seri / seed:** S11 / story3d / 3210
- **Tema / narator:** noon-clear-mountains / 
- **Durasi:** 20.6 s
- **Tokoh dan hasil:** Level 1: Zippy (sports) → ; Level 2: Tilly (taxi) → ; Level 3 (juara): Rocky (monster) → 
- **Status:** APPROVED (approve 2026-12-29)
- **Antrian:** QUEUED 2027-01-29T19:00:00Z
- **YouTube:** belum diupload

## Ep. 306 — `MW_STORY_3D_S3211`

- **Judul YouTube:** The Slowest Police Chase Ever #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S11/E306_2026-12-29_story3d/MW_STORY_3D_S3211.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S11/E306_2026-12-29_story3d/MW_STORY_3D_S3211.json` · audit: `renders/megawheel_arena/S11/E306_2026-12-29_story3d/MW_STORY_3D_S3211_audit.md`
- **Season / seri / seed:** S11 / story3d / 3211
- **Tema / narator:** morning-clear-desert / 
- **Durasi:** 20.8 s
- **Tokoh dan hasil:** Level 1: Zippy (sports) → ; Level 2: Siren (police) → 
- **Status:** APPROVED (approve 2026-12-29)
- **Antrian:** QUEUED 2027-01-30T19:00:00Z
- **YouTube:** belum diupload

## Ep. 307 — `MW_STORY_3D_S3212`

- **Judul YouTube:** Three Wishes. One Went Wrong. #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S11/E307_2026-12-29_story3d/MW_STORY_3D_S3212.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S11/E307_2026-12-29_story3d/MW_STORY_3D_S3212.json` · audit: `renders/megawheel_arena/S11/E307_2026-12-29_story3d/MW_STORY_3D_S3212_audit.md`
- **Season / seri / seed:** S11 / story3d / 3212
- **Tema / narator:** noon-clear-city / 
- **Durasi:** 20.8 s
- **Tokoh dan hasil:** Level 1: Zippy (sports) → ; Level 2: Siren (police) → 
- **Status:** APPROVED (approve 2026-12-29)
- **Antrian:** QUEUED 2027-01-31T19:00:00Z
- **YouTube:** belum diupload

## Ep. 308 — `MW_STORY_3D_S3213`

- **Judul YouTube:** He Can't Move For 15 Seconds #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S11/E308_2026-12-29_story3d/MW_STORY_3D_S3213.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S11/E308_2026-12-29_story3d/MW_STORY_3D_S3213.json` · audit: `renders/megawheel_arena/S11/E308_2026-12-29_story3d/MW_STORY_3D_S3213_audit.md`
- **Season / seri / seed:** S11 / story3d / 3213
- **Tema / narator:** noon-clear-beach / 
- **Durasi:** 21.6 s
- **Tokoh dan hasil:** Level 1: Nitro (f1) → ; Level 2: Zippy (sports) → ; Level 3 (juara): Hydro (firetruck) → 
- **Status:** APPROVED (approve 2026-12-29)
- **Antrian:** QUEUED 2027-02-01T19:00:00Z
- **YouTube:** belum diupload

## Ep. 309 — `MW_STORY_3D_S3214`

- **Judul YouTube:** The Last Ice Cream In The World #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S11/E309_2026-12-29_story3d/MW_STORY_3D_S3214.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S11/E309_2026-12-29_story3d/MW_STORY_3D_S3214.json` · audit: `renders/megawheel_arena/S11/E309_2026-12-29_story3d/MW_STORY_3D_S3214_audit.md`
- **Season / seri / seed:** S11 / story3d / 3214
- **Tema / narator:** noon-clear-desert / 
- **Durasi:** 21.2 s
- **Tokoh dan hasil:** Level 1: Rocky (monster) → ; Level 2: Buster (bus) → ; Level 3 (juara): Tilly (taxi) → ; Level 4: Sprinkles (icecream) → 
- **Status:** APPROVED (approve 2026-12-29)
- **Antrian:** QUEUED 2027-02-02T19:00:00Z
- **YouTube:** belum diupload

## Ep. 310 — `MW_STORY_3D_S3215`

- **Judul YouTube:** Why Does He Say The Opposite? #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S11/E310_2026-12-29_story3d/MW_STORY_3D_S3215.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S11/E310_2026-12-29_story3d/MW_STORY_3D_S3215.json` · audit: `renders/megawheel_arena/S11/E310_2026-12-29_story3d/MW_STORY_3D_S3215_audit.md`
- **Season / seri / seed:** S11 / story3d / 3215
- **Tema / narator:** morning-clear-countryside / 
- **Durasi:** 22.7 s
- **Tokoh dan hasil:** Level 1: Zippy (sports) → ; Level 2: Tilly (taxi) → ; Level 3 (juara): Nitro (f1) → 
- **Status:** APPROVED (approve 2026-12-29)
- **Antrian:** QUEUED 2027-02-03T19:00:00Z
- **YouTube:** belum diupload

## Ep. 311 — `MW_STORY_3D_S3216`

- **Judul YouTube:** A Fire Truck That Is Afraid Of Water #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S11/E311_2026-12-29_story3d/MW_STORY_3D_S3216.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S11/E311_2026-12-29_story3d/MW_STORY_3D_S3216.json` · audit: `renders/megawheel_arena/S11/E311_2026-12-29_story3d/MW_STORY_3D_S3216_audit.md`
- **Season / seri / seed:** S11 / story3d / 3216
- **Tema / narator:** noon-clear-countryside / 
- **Durasi:** 21.8 s
- **Tokoh dan hasil:** Level 1: Hydro (firetruck) → ; Level 2: Tilly (taxi) → 
- **Status:** APPROVED (approve 2026-12-29)
- **Antrian:** QUEUED 2027-02-04T19:00:00Z
- **YouTube:** belum diupload

## Ep. 312 — `MW_STORY_3D_S3217`

- **Judul YouTube:** Small Car. Very Big Shadow. #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S11/E312_2026-12-29_story3d/MW_STORY_3D_S3217.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S11/E312_2026-12-29_story3d/MW_STORY_3D_S3217.json` · audit: `renders/megawheel_arena/S11/E312_2026-12-29_story3d/MW_STORY_3D_S3217_audit.md`
- **Season / seri / seed:** S11 / story3d / 3217
- **Tema / narator:** morning-clear-city / 
- **Durasi:** 21.6 s
- **Tokoh dan hasil:** Level 1: Tilly (taxi) → ; Level 2: Rocky (monster) → ; Level 3 (juara): Sprinkles (icecream) → 
- **Status:** APPROVED (approve 2026-12-29)
- **Antrian:** QUEUED 2027-02-05T19:00:00Z
- **YouTube:** belum diupload

## Ep. 313 — `MW_STORY_3D_S3218`

- **Judul YouTube:** This Button Rewinds Everything #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S11/E313_2026-12-29_story3d/MW_STORY_3D_S3218.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S11/E313_2026-12-29_story3d/MW_STORY_3D_S3218.json` · audit: `renders/megawheel_arena/S11/E313_2026-12-29_story3d/MW_STORY_3D_S3218_audit.md`
- **Season / seri / seed:** S11 / story3d / 3218
- **Tema / narator:** noon-clear-city / 
- **Durasi:** 21.8 s
- **Tokoh dan hasil:** Level 1: Zippy (sports) → 
- **Status:** APPROVED (approve 2026-12-29)
- **Antrian:** QUEUED 2027-02-06T19:00:00Z
- **YouTube:** belum diupload

## Ep. 314 — `MW_STORY_3D_S3219`

- **Judul YouTube:** The Snowman Followed Him Home #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S11/E314_2026-12-29_story3d/MW_STORY_3D_S3219.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S11/E314_2026-12-29_story3d/MW_STORY_3D_S3219.json` · audit: `renders/megawheel_arena/S11/E314_2026-12-29_story3d/MW_STORY_3D_S3219_audit.md`
- **Season / seri / seed:** S11 / story3d / 3219
- **Tema / narator:** night-snow-city / 
- **Durasi:** 22.0 s
- **Tokoh dan hasil:** Level 1: Zippy (sports) → ; Level 2: Tilly (taxi) → ; Level 3 (juara): Sprinkles (icecream) → 
- **Status:** APPROVED (approve 2026-12-29)
- **Antrian:** QUEUED 2027-02-07T19:00:00Z
- **YouTube:** belum diupload

## Ep. 315 — `MW_STORY_3D_S3220`

- **Judul YouTube:** Guess Who Is Inside This Box #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S11/E315_2026-12-29_story3d/MW_STORY_3D_S3220.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S11/E315_2026-12-29_story3d/MW_STORY_3D_S3220.json` · audit: `renders/megawheel_arena/S11/E315_2026-12-29_story3d/MW_STORY_3D_S3220_audit.md`
- **Season / seri / seed:** S11 / story3d / 3220
- **Tema / narator:** noon-clear-beach / 
- **Durasi:** 21.8 s
- **Tokoh dan hasil:** Level 1: Zippy (sports) → ; Level 2: Siren (police) → ; Level 3 (juara): Tilly (taxi) → 
- **Status:** APPROVED (approve 2026-12-29)
- **Antrian:** QUEUED 2027-02-08T19:00:00Z
- **YouTube:** belum diupload

## Ep. 316 — `MW_STORY_3D_S3221`

- **Judul YouTube:** In This Race, Last Place Wins #Shorts
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S11/E316_2026-12-29_story3d/MW_STORY_3D_S3221.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S11/E316_2026-12-29_story3d/MW_STORY_3D_S3221.json` · audit: `renders/megawheel_arena/S11/E316_2026-12-29_story3d/MW_STORY_3D_S3221_audit.md`
- **Season / seri / seed:** S11 / story3d / 3221
- **Tema / narator:** noon-clear-mountains / 
- **Durasi:** 20.8 s
- **Tokoh dan hasil:** Level 1: Nitro (f1) → ; Level 2: Zippy (sports) → ; Level 3 (juara): Tilly (taxi) → ; Level 4: Buster (bus) → 
- **Status:** APPROVED (approve 2026-12-29)
- **Antrian:** QUEUED 2027-02-09T19:00:00Z
- **YouTube:** belum diupload

## Ep. 1001 — `2026-10-02_story15_e01`

- **Judul YouTube:** Sprinkles' First Race 🍦🏁 | MegaWheel Arena Story Ep. 1
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S01/STORY_1001_2026-10-02_story15/2026-10-02_story15_e01.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S01/STORY_1001_2026-10-02_story15/2026-10-02_story15_e01.json` · audit: `renders/megawheel_arena/S01/STORY_1001_2026-10-02_story15/2026-10-02_story15_e01_audit.md`
- **Season / seri / seed:** S01 / story15 / 1
- **Tema / narator:**  / 
- **Durasi:** None s
- **Tokoh dan hasil:** Level 1: Sprinkles (icecream) → story15; Level 2: Zippy (sports) → ; Level 3 (juara): Buster (bus) → ; Level 4: Rocky (monster) → ; Level 5: Siren (police) → ; Level 6: Tilly (taxi) → ; Level 7: Nitro (f1) → 
- **Status:** UPLOADED_SCHEDULED 2026-10-04T17:00:00Z (approve 2026-10-02)
- **Antrian:** SCHEDULED 2026-10-04T17:00:00Z
- **YouTube:** https://www.youtube.com/shorts/gAVCxOicZyM

## Ep. 1002 — `2026-10-07_story15_e02`

- **Judul YouTube:** Who Is Kraggor? 🦖🍦 | MegaWheel Arena Story Ep. 2
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S01/STORY_1002_2026-10-07_story15/2026-10-07_story15_e02.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S01/STORY_1002_2026-10-07_story15/2026-10-07_story15_e02.json` · audit: `renders/megawheel_arena/S01/STORY_1002_2026-10-07_story15/2026-10-07_story15_e02_audit.md`
- **Season / seri / seed:** S01 / story15 / 2
- **Tema / narator:**  / 
- **Durasi:** None s
- **Tokoh dan hasil:** Level 1: Sprinkles (icecream) → story15; Level 2: Zippy (sports) → ; Level 3 (juara): Buster (bus) → ; Level 4: Rocky (monster) → ; Level 5: Siren (police) → ; Level 6: Tilly (taxi) → ; Level 7: Nitro (f1) → 
- **Status:** UPLOADED_SCHEDULED 2026-10-11T17:00:00Z (approve 2026-10-07)
- **Antrian:** SCHEDULED 2026-10-11T17:00:00Z
- **YouTube:** https://www.youtube.com/shorts/SdByNtxACP4

## Ep. 1003 — `2026-10-23_story15_e03`

- **Judul YouTube:** The Forgotten Speedway: Can They Escape the Broken Bridge? | MegaWheel Arena Ep. 3
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S01/STORY_1003_2026-10-23_story15/2026-10-23_story15_e03.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S01/STORY_1003_2026-10-23_story15/2026-10-23_story15_e03.json` · audit: `renders/megawheel_arena/S01/STORY_1003_2026-10-23_story15/2026-10-23_story15_e03_audit.md`
- **Season / seri / seed:** S01 / story15 / 3
- **Tema / narator:**  / 
- **Durasi:** 589.164 s
- **Tokoh dan hasil:** Level 1: Sprinkles (icecream) → story15; Level 2: Zippy (sports) → ; Level 3 (juara): Rocky (monster) → ; Level 4: Buster (bus) → ; Level 5: Siren (police) → ; Level 6: Nitro (f1) → ; Level 7: Hydro (firetruck) → 
- **Status:** UPLOADED_SCHEDULED 2026-10-25T17:00:00Z (approve 2026-10-23)
- **Antrian:** SCHEDULED 2026-10-25T17:00:00Z
- **YouTube:** https://www.youtube.com/shorts/3wtRIEEN4WY

## Ep. 1501 — `2026-10-02_story15_trailer_e01`

- **Judul YouTube:** Sprinkles' First Race 🍦 Full Episode This Sunday!
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S01/STORY_1501_2026-10-02_story15_trailer/2026-10-02_story15_trailer_e01.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S01/STORY_1501_2026-10-02_story15_trailer/2026-10-02_story15_trailer_e01.json` · audit: `renders/megawheel_arena/S01/STORY_1501_2026-10-02_story15_trailer/2026-10-02_story15_trailer_e01_audit.md`
- **Season / seri / seed:** S01 / story15_trailer / 1
- **Tema / narator:**  / 
- **Durasi:** None s
- **Tokoh dan hasil:** Level 1: Sprinkles (icecream) → story15_trailer; Level 2: Zippy (sports) → ; Level 3 (juara): Buster (bus) → ; Level 4: Rocky (monster) → ; Level 5: Siren (police) → ; Level 6: Tilly (taxi) → ; Level 7: Nitro (f1) → 
- **Status:** UPLOADED_SCHEDULED 2026-10-03T21:00:00Z (approve 2026-10-02)
- **Antrian:** SCHEDULED 2026-10-03T21:00:00Z
- **YouTube:** https://www.youtube.com/shorts/BB8Lr9LwL9g

## Ep. 1502 — `2026-10-07_story15_trailer_e02`

- **Judul YouTube:** Who Is Kraggor? 🦖 Full Episode This Sunday!
- **File MP4:** `/root/video-engine/renders/megawheel_arena/S01/STORY_1502_2026-10-07_story15_trailer/2026-10-07_story15_trailer_e02.mp4`
- **Manifest:** `/root/video-engine/renders/megawheel_arena/S01/STORY_1502_2026-10-07_story15_trailer/2026-10-07_story15_trailer_e02.json` · audit: `renders/megawheel_arena/S01/STORY_1502_2026-10-07_story15_trailer/2026-10-07_story15_trailer_e02_audit.md`
- **Season / seri / seed:** S01 / story15_trailer / 2
- **Tema / narator:**  / 
- **Durasi:** None s
- **Tokoh dan hasil:** Level 1: Sprinkles (icecream) → story15_trailer; Level 2: Zippy (sports) → ; Level 3 (juara): Buster (bus) → ; Level 4: Rocky (monster) → ; Level 5: Siren (police) → ; Level 6: Tilly (taxi) → ; Level 7: Nitro (f1) → 
- **Status:** UPLOADED_SCHEDULED 2026-10-07T12:00:00Z (approve 2026-10-07)
- **Antrian:** SCHEDULED 2026-10-07T12:00:00Z
- **YouTube:** https://www.youtube.com/shorts/v4oErNoDW64
