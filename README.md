# Great Memos

A curated archive of historic business memos, strategic documents, and leadership correspondence from 112 AD to present.

![Churchill's Brevity Memo](memos/churchill-brevity.jpg)
*Winston Churchill's 1940 memo demanding concise reporting from military and government officials during WWII*

## What is this?

This site collects influential memos from business leaders, investors, politicians, and strategists. These documents showcase clear thinking, strategic vision, and decision-making at critical moments.

## How to contribute

Have a great memo? Submit a pull request:

1. Add your PDF to the `/memos` folder
2. In `index.html`, copy an existing `<li>` into the right section, in date order. Check the year, author and page count against the document itself. `data-about` is one hidden sentence that search uses.
3. Run `pip install pypdf pillow && python combine_pdfs.py` to update the combined PDF and the sitemap
4. Submit your PR with a brief description of the memo's significance

---

Made by [Third South Capital](https://thirdsouth.capital/)
