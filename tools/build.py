#!/usr/bin/env python3
"""Generate the portfolio from Pages CMS content using Python's standard library."""

import html
import json
import shutil
import tempfile
from datetime import date
from pathlib import Path, PurePosixPath
from string import Template
from urllib.parse import quote, urlsplit

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
CONTENT = ROOT / "content"
DETAIL_ROOT = "../../"


def render(template, **values):
    path = ROOT / "templates" / f"{template}.html"
    return Template(path.read_text(encoding="utf-8")).substitute(values)


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def escape(value):
    return html.escape(str(value))


def optional_text(record, key):
    return record.get(key) or ""


def metadata(*values):
    return " · ".join(escape(value) for value in values if value)


def paragraphs(value):
    return "".join(f"<p>{escape(line)}</p>" for line in value.splitlines() if line.strip())


def image(path, alt, root="", eager=False):
    if not path:
        return ""
    relative = PurePosixPath(path.lstrip("/"))
    if relative.parts[:1] != ("media",) or ".." in relative.parts or not (ASSETS / relative).is_file():
        raise ValueError(f"Media tidak ditemukan: {path}")
    loading = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return f'<img src="{root}{quote(str(relative))}" alt="{escape(alt)}" {loading}>'


def web_link(url, label, class_name):
    if not url:
        return ""
    parsed = urlsplit(url)
    if parsed.scheme not in {"https", "http"} or not parsed.netloc:
        raise ValueError(f"Tautan harus berupa URL http atau https: {url}")
    return f'<a class="{class_name}" href="{escape(url)}">{escape(label)}</a>'


def tags(values):
    items = "".join(f"<li>{escape(value)}</li>" for value in values)
    return f'<ul class="tags">{items}</ul>' if items else ""


def collection(name):
    entries = [(path.stem, read_json(path)) for path in (CONTENT / name).glob("*.json")]
    return sorted(
        entries,
        key=lambda entry: (
            not entry[1].get("featured"),
            -int(entry[1].get("year") or 0),
            entry[1]["title"].casefold(),
            entry[0],
        ),
    )


def card(slug, project, featured=False):
    cover = image(project.get("cover"), "") or '<div class="cover-placeholder"></div>'
    return render(
        "card",
        class_name="project-card project-feature" if featured else "project-card",
        url=f"proyek/{quote(slug)}/",
        cover=cover,
        metadata=metadata(project.get("category"), project.get("year")),
        title=escape(project["title"]),
        summary=escape(project["summary"]),
        tags=tags((project.get("technologies") or [])[:3]),
    )


def certificate(entry):
    photo = image(entry.get("image"), "Dokumen " + entry["title"])
    evidence = web_link(entry.get("credential_url"), "Lihat bukti", "text-link")
    description = paragraphs(optional_text(entry, "description"))
    issued = entry["year"]
    if entry.get("issued_on"):
        issued = date.fromisoformat(entry["issued_on"]).strftime("%d/%m/%Y")
    return (
        '<article class="credential">'
        f'<div class="credential-copy"><p class="eyebrow">{metadata(entry["kind"], issued)}</p>'
        f'<h3>{escape(entry["title"])}</h3><p class="issuer">{escape(entry["issuer"])}</p>'
        f"{description}{evidence}</div>{photo}</article>"
    )


def skills_section(groups):
    if not groups:
        return ""
    items = "".join(
        f'<div class="skill-group"><h4>{escape(group["title"])}</h4>'
        f'{tags(group["items"])}</div>'
        for group in groups
    )
    return f'<div class="skills"><h3>Keahlian</h3>{items}</div>'


def home_page(profile, projects, certificates):
    photo = image(profile.get("photo"), profile.get("photo_alt") or profile["name"], eager=True)
    portrait = f'<div class="hero-portrait">{photo}</div>' if photo else ""
    feature = ""
    if projects and projects[0][1].get("featured"):
        feature = card(*projects[0], featured=True)
        grid_projects = projects[1:]
    else:
        grid_projects = projects
    grid = "".join(card(*entry) for entry in grid_projects)
    project_cards = feature + (f'<div class="project-grid">{grid}</div>' if grid else "")
    contacts = (
        f'<a class="button button-primary" href="mailto:{quote(profile["email"], safe="@.+")}">Email saya</a>'
        + web_link(profile.get("instagram"), "Instagram", "button button-outline")
        + web_link(profile.get("github"), "GitHub", "button button-outline")
        + web_link(profile.get("linkedin"), "LinkedIn", "button button-outline")
    )
    return render(
        "home",
        name=escape(profile["name"]),
        headline=escape(profile["headline"]),
        intro=escape(profile["intro"]),
        portrait=portrait,
        bio=escape(profile["bio"]),
        project_count=len(projects),
        projects=project_cards or "<p>Daftar proyek sedang disiapkan.</p>",
        skills=skills_section(profile.get("skills") or []),
        certificates="".join(certificate(entry) for _, entry in certificates)
        or "<p>Daftar prestasi dan sertifikasi sedang disiapkan.</p>",
        contact_links=contacts,
    )


def figure(source, caption, eager=False):
    artwork = image(source, caption, DETAIL_ROOT, eager=eager)
    return f'<figure>{artwork}<figcaption>{escape(caption)}</figcaption></figure>'


def project_page(project):
    cover = ""
    if project.get("cover"):
        cover = figure(project["cover"], project.get("cover_alt") or project["title"], eager=True)
    contributions = "".join(
        f"<li>{escape(item)}</li>" for item in (project.get("contributions") or [])
    )
    if contributions:
        contributions = f"<section><h2>Kontribusi saya</h2><ul>{contributions}</ul></section>"
    technologies = tags(project.get("technologies") or [])
    if technologies:
        technologies = f"<section><h2>Teknologi</h2>{technologies}</section>"
    gallery = "".join(
        figure(item["image"], item["caption"])
        for item in (project.get("gallery") or [])
    )
    if gallery:
        gallery = f'<section class="project-gallery"><h2>Galeri</h2><div>{gallery}</div></section>'
    links = (
        web_link(project.get("demo_url"), "Tonton demo", "button button-dark")
        + web_link(project.get("repo_url"), "Lihat kode", "button button-light")
    )
    return render(
        "project",
        root=DETAIL_ROOT,
        title=escape(project["title"]),
        metadata=metadata(project.get("category"), project.get("year")),
        summary=escape(project["summary"]),
        cover=cover,
        description=paragraphs(project["description"]),
        contributions=contributions,
        technologies=technologies,
        gallery=gallery,
        links=f'<div class="actions">{links}</div>' if links else "",
    )


def page(profile, *, title, description, content, root=""):
    return render(
        "base", name=escape(profile["name"]), title=escape(title), description=escape(description),
        root=root, home=f"{root}index.html", content=content,
    )


def build():
    profile = read_json(CONTENT / "profile.json")
    projects = collection("projects")
    certificates = collection("certificates")
    with tempfile.TemporaryDirectory(prefix="portfolio-build-", dir=ROOT) as staging:
        output = Path(staging) / "site"
        shutil.copytree(ASSETS, output)
        homepage = page(
            profile, title=f"{profile['name']} | {profile['headline']}",
            description=profile["intro"], content=home_page(profile, projects, certificates),
        )
        (output / "index.html").write_text(homepage, encoding="utf-8")
        for slug, project in projects:
            target = output / "proyek" / slug
            target.mkdir(parents=True)
            detail = page(
                profile, title=f"{project['title']} | {profile['name']}",
                description=project["summary"], content=project_page(project), root=DETAIL_ROOT,
            )
            (target / "index.html").write_text(detail, encoding="utf-8")

        destination = ROOT / "dist"
        if destination.exists():
            shutil.rmtree(destination)
        output.rename(destination)

    print(f"dist/ siap: beranda, {len(projects)} halaman proyek, {len(certificates)} prestasi/sertifikasi.")


if __name__ == "__main__":
    build()
