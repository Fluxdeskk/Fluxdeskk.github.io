{
  "path": "docs/self-hosted-server/", "group": "Support and teams", "crumb": "Self-hosted server", "icon": "server",
  "title": "Self-Hosted Remote Desktop Server: Setup Guide | FluxDesk",
  "description": "Run your own free remote desktop server for a team: install it with Python, add members and roles, set rules, put it behind HTTPS and connect the apps.",
  "heading": "Set up a self-hosted remote desktop server",
  "lead": "Your people, your rules, your machine. The team server is free and open source.",
  "related": ["docs/remote-support/", "docs/no-port-forwarding/", "docs/ai-agents/"]
}
---
You don't need a server to connect two computers. A team server adds identities, roles, shared rules, a support queue and an audit log. Pictures and keystrokes still travel between the two computers, encrypted end to end. They don't pass through the team server, except in browser guest sessions, where it passes on data it can't read.

## What you need

- A computer that stays on, with Python 3.11 or newer.
- For more than a trial: a domain name and an HTTPS proxy, such as Caddy.
- The source of FluxDesk, which includes the server.

```sh
git clone --branch v<<version>> https://github.com/Fluxdeskk/FluxDesk.git
cd FluxDesk
```

## 1. Create the workspace

```sh
python3 -B team/service.py --db ~/fluxdesk-team.sqlite --init "Studio" --owner "Sam"
```

This prints the **owner key** once. Put it into your password manager. The database holds everything about the workspace, so keep it in a private folder and back it up.

## 2. Start it on this computer

```sh
python3 -B team/service.py --db ~/fluxdesk-team.sqlite --port 8745
```

It now answers at `http://127.0.0.1:8745`, for this computer only. That is enough to try everything.

## 3. Join from the app

In FluxDesk, open **Teams**, enter the address and your key, and choose **Join workspace**.

![Join a team: fields for the server address, the workspace key and an authenticator code](join-team-workspace "Each person joins with a key of their own.")

## 4. Add people

Under **Members**, choose **Add member** and set a name, a group and a role. The new key is shown once. Hand it over in private.

![The Members page of a workspace with names, groups and roles](team-members-roles "Members can share with people in their group. The names are made up.")

| Role | Can do |
|---|---|
| Owner | Everything, including the rules and administrators |
| Admin | Manage members, sessions and support |
| Member | Share, connect and ask for help |
| Viewer | Watch, but not share or control |
| Guest | Like a viewer, for up to 30 days |

## 5. Set the rules

**Policy** decides what a share may include, how long it lasts, how many displays it shows and at what hours. A person at the computer still approves each session, unless you turn on [unattended support](/guides/teams/#unattended-support).

![The policy page with allowed tools, duration, displays and hours](team-policy-rules "A share can never go beyond these limits.")

## 6. Open it to your network

The built-in server is meant for one computer. For a team, use a proper WSGI server behind HTTPS. This example uses Waitress and Caddy.

```sh
python3 -m venv .venv
. .venv/bin/activate
pip install waitress
export FLUXDESK_DB=~/fluxdesk-team.sqlite
python -B -c "import os,waitress; from team.service import Workspace; from team.extensions import Background; app=Workspace(os.environ['FLUXDESK_DB']); Background(app).start(); waitress.serve(app.application,host='127.0.0.1',port=8745,threads=4,max_request_body_size=32768)"
```

And in the `Caddyfile`, with your own name:

```caddyfile
team.example.com {
    reverse_proxy 127.0.0.1:8745
}
```

Caddy gets the certificate by itself. Everyone then enters `https://team.example.com` in the app, and uses the same version of FluxDesk as the server. Run one server process for each database, and never put port 8745 on the internet directly.

## The console in the browser

Open the same address in a browser and sign in with an owner or administrator key. You see members, sessions, the support queue, usage and the audit log.

![The web console of a team server with members and summary counts](team-server-web-console "The web console with sample data.")

## Your own relay

The team server doesn't carry the picture. When two computers can't reach each other directly, a relay does. To keep that in your hands too, [set your own relay list](/docs/no-port-forwarding/#what-a-relay-can-see).

## What else it can do

Single sign-on with OIDC, SAML or LDAP, a credential vault, an archive for recordings, mail, calendars, service desks such as Jira and Zendesk, device reports and scheduled jobs. Each is off until you set it up. The [Teams guide](/guides/teams/) covers them all.

> **Good to know.** The server has not been reviewed by outside experts yet. Start with a small group, keep it updated and back up the database.
