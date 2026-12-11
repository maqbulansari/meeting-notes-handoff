Q2 Onboarding Redesign Sync - Apr 14, 2026
Attendees: Maya (PM), Devon (Eng), Priya (Design), Sam (QA)

Maya: okay quick sync on onboarding v2. main thing is users are dropping off at step 3 (workspace invite).
Priya: yeah the modal feels super cluttered, I showed two mocks yesterday. Everyone liked Option B (progressive disclosure). Let's officially lock Option B so eng can start.
Devon: works for me. I'll wire up the new Step 3 React component and feature flag `onboarding_v2` by Friday EOD.
Maya: great. Also we need to update the analytics funnel events before shipping—someone needs to audit the Mixpanel event names, not sure who yet.
Sam: heads up, staging auth has been throwing 502s since this morning so QA can't verify the invite flow until infra restarts the auth pod.
Devon: yikes, yeah that's blocking my integration tests too.
Priya: oh should we also change the welcome email copy? maybe we could A/B test two subject lines next sprint, haven't talked to growth yet.
Maya: let's park the email copy A/B test for next sprint planning. Also, Sam can you write the regression checklist for the invite flow once staging is back?
Sam: yep, I'll draft the checklist by next Tuesday.
Maya: cool. One more thing—what happens if a user skips workspace invite completely? Do we show a banner later? We should ask Growth before finalizing.
