# ASCII Video Maker

যেকোনো ভিডিওকে অক্ষর (ASCII) দিয়ে আঁকা animation বানান।

## Browser-এ (phone বা computer)
`index.html` খুলুন → ভিডিও বেছে নিন → রঙ ও Detail ঠিক করুন → Record করে download করুন।
ভিডিও আপনার device-এই থাকে, কোথাও upload হয় না। Download করা ভিডিওতে sound থাকে না।

## Python দিয়ে (computer)
```bash
pip install opencv-python pygame
python ascii_video.py myvideo.mp4
python ascii_video.py myvideo.mp4 --color
```

Idea: [avishek-coding/Ascii-Pixel](https://github.com/avishek-coding/Ascii-Pixel) এর demo থেকে অনুপ্রাণিত।
