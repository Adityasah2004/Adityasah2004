<a href="https://resonera.ai">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
    <img src="assets/header-light.svg" width="100%" alt="Terminal window. Aditya, co-founder and CEO of Resonera.ai, builds AI agents that make and answer phone calls. Below, my programming languages by share of code and a year of GitHub contributions drawn as an audio waveform.">
  </picture>
</a>

I run [Resonera.ai](https://resonera.ai). Our voice agents phone people and pick up when people phone back, in Hindi, Tamil, Marathi and other Indian languages. The [API docs](https://docs.resonera.ai/guides/introduction) are public. I'm on [LinkedIn](https://www.linkedin.com/in/adityasah04).

### [NotchNux](https://github.com/Adityasah2004/NotchNux)

The black pill at the top of that terminal is a real program. NotchNux puts it on a GNOME desktop, where it shows the time, the current track or your focus timer. Point at it and it opens into tasks, notes, music, calendar, weather and system controls. When your phone rings, it shows the caller.

<img width="100%" src="https://raw.githubusercontent.com/Adityasah2004/NotchNux/main/assets/screenshots/home.png" alt="NotchNux open on its Home tab, with the next event, a task list, a focus timer and music controls">

It is plain JavaScript running inside GNOME Shell. GLSL shaders cut the glass to shape and draw the wallpaper transitions.

```sh
git clone https://github.com/Adityasah2004/NotchNux
cd NotchNux && ./install.sh
```

Needs GNOME 50 or 51 on Wayland. Log out and back in after installing.

### Also on this machine

- [`Locally-AI`](https://github.com/Adityasah2004/Locally-AI) runs chat, voice, image generation and agents on your own GPU, through llama.cpp and Vulkan.
- [`timely-sync`](https://github.com/Adityasah2004/timely-sync) is a shared calendar and task list. Its chat is encrypted on the phone with AES-256.
- [`upse-atlas`](https://github.com/Adityasah2004/upse-atlas) puts 9,000 years of Indian history on a map. The timeline squeezes the empty centuries so you don't scroll through them. [Open the map](https://upse-atlas.vercel.app).

<sub>A <a href="scripts/build_header.py">Python script</a> redraws the header every day from the GitHub API. Each waveform bar is one week, and the orange one is my busiest. The languages count code in my public repos, without forks, notebooks, HTML or CSS.</sub>
