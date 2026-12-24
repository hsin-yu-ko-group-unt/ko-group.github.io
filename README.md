# Ko Research Group website

Source of <https://ko-research.org>, built with Jekyll and published by GitHub Pages from the `gh-pages` branch.

## Preview

Run `bash preview.sh`, then open <http://localhost:4000>.

## Add a publication

Add the paper to the public Zotero group [Ko-Research (public)](https://www.zotero.org/groups/5371872/ko-research_public). Every Monday, a GitHub Action reads the group and opens a pull request if anything changed; merge it to publish. To run it sooner, open **Actions > Sync publications from Zotero > Run workflow**, or run `python3 scripts/sync_publications.py` and commit the result.

- **Data and code:** add lines like these to the paper's *Extra* field in Zotero. Do not add Zenodo records as separate items.

  ```
  Data: 10.5281/zenodo.1234567
  Code: 10.5281/zenodo.7654321
  ```

- **Research highlights:** edit `_data/publication_extras.yml` (`recent` puts a paper on the Home and Research pages, `highlight` on the Research page only). Images go in `images/pubpic/`.
- `_data/publications.json` is generated, so do not edit it by hand.

One-time setup: in the repository's **Settings > Actions > General**, turn on **Allow GitHub Actions to create and approve pull requests**. GitHub pauses scheduled workflows after 60 days without repository activity; re-enable them on the Actions tab.

## Add a person

Edit `_data/team_members.yml` and put a square photo in `images/teampic/`. Without a photo, a placeholder is shown. For a personal page, copy a file in `_pages/team/` such as `teresa_shah.md` and change the name in it; the Team page then links to it, except for undergraduate and TAMS students (`level: 1`). Degrees (`education`) and `bio` appear only on the personal page, and anything written below the second `---` in the file is added there too. When someone leaves, set `level: -1` instead of deleting them: everyone in this file, alumni included, is shown in bold green in the publication list the next time the sync runs. Names must match Zotero (first name and surname).

## Add news

Add an entry at the top of `_data/news.yml`. Put the picture in `images/newspic/`, resized to about 1200 pixels (for example `cwebp -resize 1200 0 photo.jpg -o photo-web.webp`), and give its path relative to that folder.

## Photo gallery

Add photos to the shared Google Photos album. A daily GitHub Action copies the photo list to `_data/gallery.json` and publishes it directly. To run it sooner, open **Actions > Sync photo gallery from Google Photos > Run workflow**. To use another album, change `ALBUM` in `scripts/sync_gallery.py`. Because the Action commits to `gh-pages`, run `git pull --rebase` before you push.

## Credits

Based on the [Allan Lab website](https://github.com/mpa139/allanlab), released under the MIT License.
