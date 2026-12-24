#!/usr/bin/env python3
"""GitHub sentinel / Sentinella GitHub (smart-home-cards, shc-github-card).

IT: segnala issue, pull request e discussioni IN ATTESA DI RISPOSTA: nei repo di OWNER e in quelli di altri
    dove OWNER e' coinvolto (Search API). Scrive /config/.github_sentinella/summary.json per la card.
EN: reports issues, pull requests and discussions WAITING FOR A REPLY: in OWNER's repos and in other people's
    repos where OWNER is involved (Search API). Writes /config/.github_sentinella/summary.json for the card.

Uso / Usage:
  github_sentinella.py --owner TUO_LOGIN --list
  github_sentinella.py --owner TUO_LOGIN --notify [--prima-volta-tutto]

Opzioni / Options (o variabili d'ambiente / or environment variables):
  --owner LOGIN        tuo nome utente GitHub / your GitHub login      (GITHUB_SENTINELLA_OWNER)  OBBLIGATORIO / REQUIRED
  --dir CARTELLA       cartella di lavoro / working folder             (GITHUB_SENTINELLA_DIR)    default /config/.github_sentinella
  --token-file FILE    file con il token / token file                  (GITHUB_SENTINELLA_TOKEN_FILE) default <dir>/token
  --list               stampa l'elenco / print the list
  --notify             stampa il testo da notificare (solo novita') / print text to notify (news only)
  --prima-volta-tutto  con --notify: considera nuove tutte le voci / treat every item as new

Solo libreria standard. Il token viene solo letto dal file e non e' mai stampato.
Standard library only. The token is only read from the file and is never printed.
Errori: messaggio su stderr, nessun output su stdout, exit 0, stato intatto.
Errors: message on stderr, nothing on stdout, exit 0, state untouched.
"""
import argparse, datetime, json, os, sys, time, urllib.request, urllib.error

DIR = os.environ.get("GITHUB_SENTINELLA_DIR", "/config/.github_sentinella")
TOKEN_FILE = os.environ.get("GITHUB_SENTINELLA_TOKEN_FILE", "")
OWNER = os.environ.get("GITHUB_SENTINELLA_OWNER", "")
DEADLINE = time.time() + 50  # Home Assistant shell_command: 60 s
MAXCHARS = 3500


def token():
    with open(TOKEN_FILE or os.path.join(DIR, "token")) as f:
        return f.read().strip()


TOKEN = None


def _req(url, data=None):
    left = DEADLINE - time.time()
    if left < 3:
        raise TimeoutError("tempo esaurito")
    h = {"Authorization": "Bearer " + TOKEN, "Accept": "application/vnd.github+json",
         "User-Agent": "ha-github-sentinella"}
    req = urllib.request.Request(url, data=data, headers=h, method="POST" if data else "GET")
    with urllib.request.urlopen(req, timeout=min(15, left)) as r:
        return json.load(r)


def get(url):
    return _req(url)


def gql(query, variables):
    res = _req("https://api.github.com/graphql",
               json.dumps({"query": query, "variables": variables}).encode())
    if res.get("errors") and not res.get("data"):
        raise RuntimeError("graphql error")
    return res


def login(u):
    return (u or {}).get("login", "?")


def last_comment(it):
    """Ultimo commento di issue/PR: (login, id, data) oppure None."""
    n = it.get("comments") or 0
    if not n:
        return None
    # ultima pagina da 100 commenti; i bot (login che finisce con [bot]) non contano
    c = get(f"{it['comments_url']}?per_page=100&page={(n - 1) // 100 + 1}")
    c = [x for x in (c or []) if not login(x.get("user")).endswith("[bot]")]
    if not c:
        return None
    return login(c[-1].get("user")), str(c[-1]["id"]), c[-1]["created_at"]


def item_from_issue(it, repo, own):
    last = last_comment(it)
    author = login(it.get("user"))
    if last:
        lg, lid, ld = last
    else:
        lg, lid, ld = author, "open-" + it["created_at"], it["created_at"]
    return dict(key=f"{repo}#{it['number']}", tipo="PR" if "pull_request" in it else "ISSUE",
                repo=repo, num=it["number"], autore=author, titolo=it["title"],
                last=lg, data=ld[:10], lid=lid, url=it["html_url"], own=own,
                commentata=bool(last))


def collect():
    items = []
    errs = []
    # a) repo propri
    repos = [r for r in get(f"https://api.github.com/users/{OWNER}/repos?per_page=100&type=owner")
             if not r.get("archived")]
    for r in repos:
        name = r["name"]
        full = f"{OWNER}/{name}"
        try:
            if r.get("open_issues_count"):
                for it in get(f"https://api.github.com/repos/{full}/issues?state=open&per_page=100"):
                    d = item_from_issue(it, full, True)
                    if d["last"].lower() != OWNER.lower():
                        items.append(d)
            if r.get("has_discussions"):
                q = """query($o:String!,$n:String!){repository(owner:$o,name:$n){discussions(first:30,
                orderBy:{field:UPDATED_AT,direction:DESC}){nodes{number title closed updatedAt url
                author{login} comments(last:1){nodes{author{login} replies(last:1){nodes{author{login}}}}}}}}}"""
                nodes = gql(q, {"o": OWNER, "n": name})["data"]["repository"]["discussions"]["nodes"]
                for d in nodes:
                    if d["closed"]:
                        continue
                    author = login(d["author"])
                    last = author
                    cn = d["comments"]["nodes"]
                    if cn:
                        last = login(cn[-1]["author"])
                        rn = cn[-1]["replies"]["nodes"]
                        if rn:
                            last = login(rn[-1]["author"])
                    if last.lower() != OWNER.lower():
                        items.append(dict(key=f"{full}#{d['number']}", tipo="DISC", repo=full,
                                          num=d["number"], autore=author, titolo=d["title"],
                                          last=last, data=d["updatedAt"][:10], lid=d["updatedAt"],
                                          url=d["url"], own=True, commentata=bool(cn)))
        except TimeoutError:
            raise
        except Exception as e:
            errs.append(f"{name}: {type(e).__name__}")
    # b) repo di altri (Search API: serve is:issue / is:pull-request, 2 chiamate)
    for tp in ("is:issue", "is:pull-request"):
        q = urllib.request.quote(f"involves:{OWNER} -user:{OWNER} is:open {tp}")
        res = get(f"https://api.github.com/search/issues?q={q}&per_page=50&sort=updated")
        for it in res.get("items", []):
            repo = it["repository_url"].split("/repos/")[-1]
            try:
                d = item_from_issue(it, repo, False)
            except TimeoutError:
                raise
            except Exception as e:
                errs.append(f"{repo}: {type(e).__name__}")
                continue
            if d["last"].lower() != OWNER.lower():
                items.append(d)
    return items, errs


def riga(d):
    return (f"ATTESA {d['tipo']} {d['repo']}#{d['num']} [{d['autore']}] {d['titolo']} "
            f"(ultimo: {d['last']}, {d['data']}) {d['url']}")


def cmd_list(items):
    for sez, own in (("MIEI REPO", True), ("REPO DI ALTRI", False)):
        sel = [d for d in items if d["own"] == own]
        if sel:
            print(f"== {sez} ==")
            for d in sel:
                print(riga(d))


NOMI = {"ISSUE": "issue", "PR": "PR", "DISC": "discussione"}


def messaggio(d, nuovo):
    t = NOMI[d["tipo"]]
    repo = d["repo"].replace(OWNER + "/", "") if d["own"] else d["repo"]
    if nuovo and not d["commentata"]:
        s = f"Nuova {t} #{d['num']} su {repo} da {d['autore']}: {d['titolo']}"
    elif d["own"]:
        s = f"Nuovo commento di {d['last']} su {t} #{d['num']} di {repo}: {d['titolo']}"
    else:
        s = f"Risposta di {d['last']} alla tua {t} #{d['num']} su {repo}: {d['titolo']}"
    return s + "\n" + d["url"]


def cmd_notify(items, tutto):
    path = os.path.join(DIR, "state.json")
    primo = not os.path.exists(path)
    try:
        with open(path) as f:
            old = json.load(f)
    except Exception:
        old = {}
    if tutto:
        old = {}
    new = {d["key"]: d["lid"] for d in items}
    out = []
    if not primo or tutto:
        for d in items:
            if old.get(d["key"]) != d["lid"]:
                out.append(messaggio(d, d["key"] not in old))
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        json.dump(new, f)
    os.chmod(tmp, 0o600)
    os.replace(tmp, path)
    if out:
        txt = "Sentinella GitHub\n\n" + "\n\n".join(out)
        if len(txt) > MAXCHARS:
            txt = txt[:MAXCHARS - 20].rsplit("\n", 1)[0] + "\n[...altre]"
        print(txt)


def scrivi_summary(items, err):
    """Riepilogo per il sensore HA (scrittura atomica). Errore: aggiorna solo last_run/last_error."""
    path = os.path.join(DIR, "summary.json")
    now = datetime.datetime.now().astimezone().isoformat(timespec="seconds")
    try:
        with open(path) as f:
            s = json.load(f)
    except Exception:
        s = {"items": [], "mie": 0, "altri": 0, "altri_vecchie": 0}
    s["last_run"] = now
    s["last_error"] = err
    if items is not None:
        limite = (datetime.date.today() - datetime.timedelta(days=30)).isoformat()
        tenute, vecchie = [], 0
        for d in items:
            if not d["own"] and d["data"] < limite:  # repo di altri: solo ultimi 30 giorni / others: last 30 days only
                vecchie += 1
                continue
            tenute.append({k: d[k] for k in ("tipo", "repo", "num", "titolo", "autore", "last", "data", "url", "own")})
        s["items"] = tenute
        s["mie"] = sum(1 for d in tenute if d["own"])
        s["altri"] = len(tenute) - s["mie"]
        s["altri_vecchie"] = vecchie
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        json.dump(s, f, ensure_ascii=False)
    os.replace(tmp, path)


def main():
    global TOKEN, OWNER, DIR, TOKEN_FILE
    p = argparse.ArgumentParser(description="GitHub sentinel / Sentinella GitHub")
    p.add_argument("--owner", default=OWNER)
    p.add_argument("--dir", default=DIR)
    p.add_argument("--token-file", default=TOKEN_FILE)
    p.add_argument("--list", action="store_true")
    p.add_argument("--notify", action="store_true")
    p.add_argument("--prima-volta-tutto", action="store_true")
    o = p.parse_args()
    OWNER, DIR, TOKEN_FILE = o.owner.strip(), o.dir, o.token_file
    if not OWNER:
        print("sentinella errore: manca --owner (il tuo login GitHub) / missing --owner (your GitHub login)",
              file=sys.stderr)
        return 0
    os.makedirs(DIR, exist_ok=True)
    a = []
    if o.list:
        a.append("--list")
    if o.notify or not o.list:
        a.append("--notify")
    if o.prima_volta_tutto:
        a.append("--prima-volta-tutto")
    try:
        TOKEN = token()
        items, errs = collect()
    except Exception as e:
        code = getattr(e, "code", "")
        print(f"sentinella errore: {type(e).__name__} {code}", file=sys.stderr)
        try:
            scrivi_summary(None, f"{type(e).__name__} {code}".strip())
        except Exception:
            pass
        return 0
    if errs:  # errori parziali: non toccare lo stato
        print("sentinella errori parziali: " + "; ".join(errs), file=sys.stderr)
        try:
            scrivi_summary(None, "parziale: " + "; ".join(errs))
        except Exception:
            pass
        return 0
    try:
        scrivi_summary(items, None)
    except Exception as e:
        print(f"sentinella summary: {type(e).__name__}", file=sys.stderr)
    try:
        if "--list" in a:
            cmd_list(items)
        else:
            cmd_notify(items, "--prima-volta-tutto" in a)
    except Exception as e:
        print(f"sentinella errore: {type(e).__name__}", file=sys.stderr)
    return 0


sys.exit(main())
