# The short version

Paste this into an issue and tick things off. Each number matches the full entry in the [README](README.md).

## Who is calling

- [ ] 1. Requests with no token get 401, including `tools/list`
- [ ] 2. A valid token issued for another service is refused
- [ ] 3. The caller's token is never sent on to another API
- [ ] 4. Each new OAuth client gets its own consent page
- [ ] 5. Customer A can't reach customer B's data by changing an ID in any tool
- [ ] 6. State handles and session IDs work only for the user who created them
- [ ] 7. An edited, expired or borrowed `requestState` is refused
- [ ] 8. A request whose headers and body disagree gets 400
- [ ] 9. Normal users' tokens carry only the permissions they need
- [ ] 10. Local servers refuse an unknown `Origin` and `Host`

## What the model reads

- [ ] 11. Instructions planted in emails, tickets and pages can't trigger a harmful action
- [ ] 12. Someone has read the full description of every connected tool
- [ ] 13. Parameter names, extra fields and error messages were reviewed too
- [ ] 14. Servers that touch money, email or customer data are kept apart from ones we don't control
- [ ] 15. A changed tool definition or command needs a new approval
- [ ] 16. No agent can read private data, read outside text and send data out, all at once

## What the tools can do

- [ ] 17. Shell, SQL and option characters in arguments have no effect
- [ ] 18. File tools can't leave their folder through `..`, links or similar names
- [ ] 19. Tools can't fetch internal addresses, directly or through a redirect
- [ ] 20. Deleting, sending, paying and running code need approval, and the server enforces limits

## What you install and run

- [ ] 21. Every third-party server has a pinned version and a known publisher
- [ ] 22. Clients are up to date and open only `https` sign-in addresses
- [ ] 23. No keys in config files, repositories, logs or tool results
- [ ] 24. There is one list of all MCP servers in use, each with an owner
- [ ] 25. Every tool call can be traced to a user, with its arguments and result

Tested by:

Date:

Version tested:
