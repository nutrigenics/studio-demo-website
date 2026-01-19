import os

# Base directory for the site
BASE_DIR = "."

# Content dictionary mapping relative file paths to their content data
pages = {
    # Product
    "features.html": {
        "title": "Features",
        "subtitle": "Everything you need to build better software.",
        "content": """
            <div class="content-block">
                <h2>Issue Tracking</h2>
                <p>Synapse provides a powerful issue tracking system that adapts to your workflow. Unlike legacy tools, Synapse is built for speed and keyboard-first interaction.</p>
                <ul>
                    <li><strong>Fast Issue Creation:</strong> Create issues from anywhere with global shortcuts.</li>
                    <li><strong>Custom Views:</strong> Filter and sort issues to create the perfect view for your daily work.</li>
                    <li><strong>Sub-issues:</strong> Break down complex work into manageable pieces with infinite nesting.</li>
                    <li><strong>Issue Constraints:</strong> Enforce required fields and validation rules per team.</li>
                </ul>
            </div>
            
            <div class="content-block">
                <h2>Cycles & Sprints</h2>
                <p>Automate your sprint planning with Cycles. Synapse helps you maintain momentum by handling the administrative overhead of agile development.</p>
                <ul>
                    <li><strong>Automated Rollover:</strong> Unfinished issues automatically move to the next cycle.</li>
                    <li><strong>Velocity Tracking:</strong> Visual burn-up and burn-down charts calculated in real-time.</li>
                    <li><strong>Capacity Planning:</strong> Set team capacity and see workload distribution instantly.</li>
                    <li><strong>Retrospectives:</strong> Built-in templates for end-of-cycle reviews.</li>
                </ul>
            </div>

            <div class="content-block">
                <h2>Roadmaps</h2>
                <p>Keep the big picture in focus. Roadmaps in Synapse allow you to plan across teams and time horizons without losing track of the details.</p>
                <p>Visualize dependencies, set milestones, and track progress against target dates. Share live roadmap links with stakeholders that stay up to date automatically.</p>
            </div>

            <div class="content-block">
                <h2>Workflows</h2>
                <p>Define how work moves from start to finish. Synapse supports custom workflow states for different teams (e.g., Design, Engineering, QA).</p>
                <p>Automate state transitions based on Git events. For example, moving an issue to "In Review" when a PR is opened, and "Done" when it's merged.</p>
            </div>
        """
    },
    "integrations.html": {
        "title": "Integrations",
        "subtitle": "Connect Synapse with your favorite tools.",
        "content": """
            <p class="intro-text">Synapse plays well with others. We support over 50 native integrations to keep your work in sync across your entire stack.</p>

            <div class="content-block">
                <h2>Engineering</h2>
                <div class="integrations-list">
                    <div class="integration-item">
                        <h3>GitHub</h3>
                        <p>Bi-directional sync. Autolink PRs, close issues from commit messages, and sync labels.</p>
                    </div>
                    <div class="integration-item">
                        <h3>GitLab</h3>
                        <p>Full support for GitLab CI/CD, Merge Requests, and issue referencing.</p>
                    </div>
                    <div class="integration-item">
                        <h3>Sentry</h3>
                        <p>Automatically create Synapse issues from Sentry errors with stack traces included.</p>
                    </div>
                </div>
            </div>

            <div class="content-block">
                <h2>Communication</h2>
                <div class="integrations-list">
                    <div class="integration-item">
                        <h3>Slack</h3>
                        <p>Create issues from messages, get personal notifications, and unfurl issue links with rich previews.</p>
                    </div>
                    <div class="integration-item">
                        <h3>Discord</h3>
                        <p>Receive channel notifications for team activity and manage issues via slash commands.</p>
                    </div>
                    <div class="integration-item">
                        <h3>Microsoft Teams</h3>
                        <p>Enterprise-grade integration for team channels and personal alerts.</p>
                    </div>
                </div>
            </div>

            <div class="content-block">
                <h2>Design</h2>
                <div class="integrations-list">
                    <div class="integration-item">
                        <h3>Figma</h3>
                        <p>Embed live Figma files directly into issue descriptions and comments.</p>
                    </div>
                </div>
            </div>
        """
    },
    "pricing.html": {
        "title": "Pricing",
        "subtitle": "Fair pricing for teams of all sizes.",
        "content": """
            <p style="text-align: center; margin-bottom: 40px;">All plans include a 14-day free trial. No credit card required.</p>
            
            <div class="pricing-table">
                <table>
                    <thead>
                        <tr>
                            <th style="width: 25%;">Feature</th>
                            <th style="width: 25%;">Free</th>
                            <th style="width: 25%;">Pro ($8/mo)</th>
                            <th style="width: 25%;">Enterprise</th>
                        </tr>
                    </thead>
                    <tbody>
                        <tr>
                            <td><strong>Members</strong></td>
                            <td>Up to 10</td>
                            <td>Unlimited</td>
                            <td>Unlimited</td>
                        </tr>
                        <tr>
                            <td><strong>Issue History</strong></td>
                            <td>1 Month</td>
                            <td>Unlimited</td>
                            <td>Unlimited</td>
                        </tr>
                        <tr>
                            <td><strong>File Uploads</strong></td>
                            <td>10 MB limit</td>
                            <td>500 MB limit</td>
                            <td>Unlimited</td>
                        </tr>
                        <tr>
                            <td><strong>Integrations</strong></td>
                            <td>Basic (GitHub, Slack)</td>
                            <td>All Standard</td>
                            <td>All + Custom</td>
                        </tr>
                        <tr>
                            <td><strong>Admin Controls</strong></td>
                            <td>Basic</td>
                            <td>Advanced Roles</td>
                            <td>SAML SSO & SCIM</td>
                        </tr>
                         <tr>
                            <td><strong>Support</strong></td>
                            <td>Community</td>
                            <td>Priority Email</td>
                            <td>Dedicated CSM</td>
                        </tr>
                    </tbody>
                </table>
            </div>

            <div class="content-block">
                <h2>Frequently Asked Questions</h2>
                <div class="faq-list">
                    <div class="faq-item">
                        <h3>Do you offer a free trial?</h3>
                        <p>Yes, the Pro plan comes with a 14-day free trial. You can downgrade to the Free plan at any time.</p>
                    </div>
                    <div class="faq-item">
                        <h3>Is there a discount for startups?</h3>
                        <p>Yes! Eligible startups with <$5M raised can get 12 months of Synapse Pro for free. Contact sales to apply.</p>
                    </div>
                    <div class="faq-item">
                        <h3>Can we pay via invoice?</h3>
                        <p>Invoices are available for Enterprise plans or annual Pro contracts over $5,000.</p>
                    </div>
                </div>
            </div>
        """
    },
    # Legal
    "legal/privacy.html": {
        "title": "Privacy Policy",
        "subtitle": "Last updated: January 2024",
        "content": """
            <p>At Synapse, we take your privacy seriously. This policy describes how we collect, use, and protect your data.</p>
            
            <h3>1. Information We Collect</h3>
            <p>We collect information you provide directly to us, such as when you create an account, update your profile, or use our interactive features.</p>
            <ul>
                <li><strong>Account Information:</strong> Name, email address, password, and profile picture.</li>
                <li><strong>Content:</strong> Issues, comments, attachments, and project data you contribute.</li>
                <li><strong>Usage Data:</strong> Information about how you interact with our services, including log files and device information.</li>
            </ul>

            <h3>2. How We Use Information</h3>
            <p>We use the information we collect to provide, maintain, and improve our services, including to:</p>
            <ul>
                <li>Process transactions and send related information.</li>
                <li>Send technical notices, updates, security alerts, and support messages.</li>
                <li>Respond to your comments, questions, and customer service requests.</li>
                <li>Monitor and analyze trends, usage, and activities in connection with our services.</li>
            </ul>

            <h3>3. Data Sharing</h3>
            <p>We do not share your personal information with third parties except as described in this policy. We may share data with vendors, consultants, and other service providers who need access to such information to carry out work on our behalf.</p>

            <h3>4. Data Security</h3>
            <p>We use industry-standard encryption (AES-256) to protect your data in transit and at rest. We regularly undergo security audits and penetration testing to ensure the safety of your information.</p>
            
            <h3>5. Contact Us</h3>
            <p>If you have any questions about this Privacy Policy, please contact us at privacy@synapse.dev.</p>
        """
    },
    "legal/terms.html": {
        "title": "Terms of Service",
        "subtitle": "Please read these terms carefully before using Synapse.",
        "content": """
            <p>By accessing or using Synapse, you agree to be bound by these Terms of Service. If you do not agree to these Terms, you may not access or use the Service.</p>
            
            <h3>1. Use of Service</h3>
            <p>Synapse grants you a limited, non-exclusive, non-transferable, and revocable license to use our services for your internal business purposes, subject to these Terms.</p>
            
            <h3>2. User Responsibilities</h3>
            <p>You are responsible for maintaining the security of your account credentials and for all activities that occur under your account. You must notify us immediately of any unauthorized access or use of your account.</p>
            
            <h3>3. Content Ownership</h3>
            <p>You retain all rights and ownership of the content you upload to Synapse. We do not claim any ownership rights over your data. You grant us a license to host, copy, and display your content solely as necessary to provide the Service.</p>
            
            <h3>4. Acceptable Use</h3>
            <p>You agree not to use the Service to:</p>
            <ul>
                <li>Violate any laws or regulations.</li>
                <li>Infringe upon the intellectual property rights of others.</li>
                <li>Transmit viruses, malware, or other harmful code.</li>
                <li>Attempt to gain unauthorized access to our systems or networks.</li>
            </ul>
            
            <h3>5. Termination</h3>
            <p>We may terminate or suspend your access to the Service immediately, without prior notice or liability, for any reason whatsoever, including without limitation if you breach the Terms.</p>
        """
    },
    "legal/security.html": {
        "title": "Security",
        "subtitle": "Enterprise-grade security protection you can trust.",
        "content": """
            <p>Security is not an afterthought at Synapse; it is a foundational principle of our engineering culture. We rely on the most advanced security practices to keep your data safe.</p>
            
            <div class="content-block">
                <h2>Compliance & Certifications</h2>
                <p>Synapse is <strong>SOC 2 Type II compliant</strong>. We undergo annual third-party audits to verify the effectiveness of our security controls. We are also GDPR and CCPA compliant.</p>
            </div>

            <div class="content-block">
                <h2>Infrastructure Security</h2>
                <p>Our infrastructure is hosted on Amazon Web Services (AWS) in US and EU regions. We utilize rigorous security groups, VPC isolation, and multi-factor authentication for all administrative access.</p>
                <ul>
                    <li><strong>Encryption:</strong> Data is encrypted at rest using AES-256 and in transit via TLS 1.3.</li>
                    <li><strong>Backups:</strong> Continuous encrypted backups ensure point-in-time recovery capabilities.</li>
                </ul>
            </div>

            <div class="content-block">
                <h2>Application Security</h2>
                <p>We employ a robust SDLC that includes:</p>
                <ul>
                    <li>Static and dynamic code analysis.</li>
                    <li>Regular penetration testing by independent security firms.</li>
                    <li>Bug bounty program to incentivize responsible disclosure.</li>
                </ul>
            </div>
            
            <div class="content-block">
                <h2>Report a Vulnerability</h2>
                <p>If you believe you have found a security vulnerability in Synapse, please report it to us at security@synapse.dev.</p>
            </div>
        """
    },
    "legal/dpa.html": {
        "title": "Data Processing Agreement",
        "subtitle": "GDPR and CCPA Compliance for your data.",
        "content": """
            <p>This Data Processing Agreement ("DPA") forms part of the Master Services Agreement between Synapse and the Customer.</p>
            <p>This DPA reflects the parties' agreement with respect to the terms governing the processing of Personal Data under the Agreement. It is designed to ensure compliance with the General Data Protection Regulation (GDPR) and the California Consumer Privacy Act (CCPA).</p>
            
            <h3>1. Definitions</h3>
            <p>"Personal Data" means any information relating to an identified or identifiable natural person.</p>
            <p>"Processing" means any operation or set of operations which is performed on Personal Data.</p>
            
            <h3>2. Roles of the Parties</h3>
            <p>The parties acknowledge and agree that with regard to the Processing of Personal Data, Customer is the Controller and Synapse is the Processor.</p>
            
            <h3>3. Obligations of Processor</h3>
            <p>Synapse shall process Personal Data only on documented instructions from the Customer. We shall ensure that persons authorized to process the Personal Data have committed themselves to confidentiality.</p>
            
            <h3>4. International Transfers</h3>
            <p>Any transfer of Personal Data to a third country outside the EU/EEA shall be subject to the Standard Contractual Clauses (SCCs) approved by the European Commission.</p>
        """
    },
    # Company
    "company/about.html": {
        "title": "About Us",
        "subtitle": "We're building the future of work for software teams.",
        "content": """
            <div class="content-block">
                <h2>Our Mission</h2>
                <p>Synapse was founded in 2023 with a mission to make software development more efficient and enjoyable. We believe that tools should not get in the way of creativity. They should enhance it. That's why we built Synapse: a project management tool that feels like a natural extension of your thought process.</p>
            </div>

            <div class="content-block">
                <h2>Our Story</h2>
                <p>Our founders met while engineering at a hyper-growth startup. They were frustrated by the existing tools in the market: slow, clunky, and designed for managers rather than makers. They set out to build a tool that they would actually enjoy using every day. A tool that was fast, keyboard-centric, and beautifully designed.</p>
            </div>
            
            <div class="content-block">
                <h2>Our Values</h2>
                <ul>
                    <li><strong>Craftsmanship:</strong> We care deeply about the details. Every pixel, every interaction, every line of code matters.</li>
                    <li><strong>Speed:</strong> Speed is a feature. We optimize for performance in everything we do.</li>
                    <li><strong>Transparency:</strong> We build in public and are open about our roadmap and challenges.</li>
                </ul>
            </div>
        """
    },
    "company/careers.html": {
        "title": "Careers",
        "subtitle": "Join us on our mission to redefine productivity.",
        "content": """
            <p>We're looking for talented individuals to help us build the next generation of project management tools. We are a remote-first company with team members across 12 countries.</p>
            
            <div class="content-block">
                <h2>Why Join Synapse?</h2>
                <ul>
                    <li><strong>Remote-First:</strong> Work from anywhere in the world.</li>
                    <li><strong>Competitive Pay:</strong> Top-tier salary and equity packages.</li>
                    <li><strong>Annual Retreats:</strong> We meet up once a year in an exciting location.</li>
                    <li><strong>Home Office Stipend:</strong> $2,000 to set up your dream workspace.</li>
                </ul>
            </div>

            <h3>Open Positions</h3>
            <div class="job-list">
                <div class="job-item">
                    <h4>Senior Frontend Engineer</h4>
                    <p>Remote (Global) • Engineering • $160k - $220k</p>
                    <p>Help us build our high-performance React application and design system.</p>
                </div>
                 <div class="job-item">
                    <h4>Product Designer</h4>
                    <p>Remote (US/EU) • Design • $140k - $190k</p>
                    <p>Own the user experience and visual design of key product features.</p>
                </div>
                <div class="job-item">
                    <h4>Developer Advocate</h4>
                    <p>Remote (Global) • Marketing • $120k - $170k</p>
                    <p>Connect with our community and create technical content.</p>
                </div>
                <div class="job-item">
                    <h4>Backend Engineer (Go)</h4>
                    <p>Remote (Global) • Engineering • $160k - $220k</p>
                    <p>Scale our real-time sync engine and GraphQL API.</p>
                </div>
            </div>
        """
    },
    "company/press.html": {
        "title": "Press",
        "subtitle": "News, brand assets, and media resources.",
        "content": """
            <p>Latest news and updates from the Synapse team.</p>
            
            <div class="content-block">
                <h2>In the News</h2>
                <ul>
                    <li><a href="#">TechCrunch: Synapse raises Series A to fix project management</a></li>
                    <li><a href="#">The Verge: Why developers are flocking to Synapse</a></li>
                    <li><a href="#">Hacker News: Show HN: Synapse 2.0</a></li>
                </ul>
            </div>

            <div class="content-block">
                <h2>Brand Assets</h2>
                <p>Download our official logos and product screenshots for media use. Please do not modify our logo or use it in a confusing way.</p>
                <ul>
                    <li><a href="#">Logo Pack (SVG/PNG)</a> - Includes light and dark mode variants.</li>
                    <li><a href="#">Product Screenshots (4K)</a> - High-res shots of the dashboard and roadmap.</li>
                    <li><a href="#">Brand Guidelines (PDF)</a> - Colors, typography, and spacing.</li>
                </ul>
            </div>
            
            <div class="content-block">
                <h2>Media Contact</h2>
                <p>For press inquiries, please contact press@synapse.dev.</p>
            </div>
        """
    },
    # Resources
    "resources/blog.html": {
        "title": "Blog",
        "subtitle": "Thoughts on software development, productivity, and design.",
        "content": """
             <div class="blog-list">
                <article class="blog-post" style="margin-bottom: 40px;">
                    <h3 style="margin-bottom: 8px;"><a href="#" style="text-decoration: none; color: inherit;">The Art of the Sprint</a></h3>
                    <p class="meta" style="color: #6b7280; font-size: 0.9em; margin-bottom: 12px;">Jan 15, 2024 • 5 min read</p>
                    <p>How strict time-boxing can actually increase creativity rather than stifle it. We explore the psychology behind deadlines and how to use them to your advantage.</p>
                </article>
                 <article class="blog-post" style="margin-bottom: 40px;">
                    <h3 style="margin-bottom: 8px;"><a href="#" style="text-decoration: none; color: inherit;">Why We Rewrote Our Sync Engine in Rust</a></h3>
                    <p class="meta" style="color: #6b7280; font-size: 0.9em; margin-bottom: 12px;">Dec 20, 2023 • 12 min read</p>
                    <p>A deep dive into the technical challenges of real-time collaboration at scale. We moved from Node.js to Rust and saw a 10x performance improvement.</p>
                </article>
                <article class="blog-post" style="margin-bottom: 40px;">
                    <h3 style="margin-bottom: 8px;"><a href="#" style="text-decoration: none; color: inherit;">Introducing Synapse 2.0</a></h3>
                    <p class="meta" style="color: #6b7280; font-size: 0.9em; margin-bottom: 12px;">Nov 10, 2023 • 3 min read</p>
                    <p>A new design, faster performance, and more powerful features. Read about the biggest update in our history.</p>
                </article>
                <article class="blog-post" style="margin-bottom: 40px;">
                    <h3 style="margin-bottom: 8px;"><a href="#" style="text-decoration: none; color: inherit;">Designing for Flow State</a></h3>
                    <p class="meta" style="color: #6b7280; font-size: 0.9em; margin-bottom: 12px;">Oct 25, 2023 • 7 min read</p>
                    <p>How we design our UI to minimize interruptions and keep you in the zone.</p>
                </article>
            </div>
        """
    },
    "resources/community.html": {
        "title": "Community",
        "subtitle": "Connect with thousands of other Synapse users.",
        "content": """
            <p>Join our thriving community of developers, product managers, and designers. Share tips, get help, and shape the future of Synapse.</p>
            
            <div class="community-links" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 24px; margin-top: 40px;">
                <div class="link-item" style="padding: 24px; border: 1px solid #e5e7eb; border-radius: 8px;">
                    <h3>Discord Server</h3>
                    <p>Chat with 10,000+ members in real-time. Channels for support, feature requests, and showcase.</p>
                    <a href="#" style="display: inline-block; margin-top: 12px; font-weight: 500;">Join Discord →</a>
                </div>
                <div class="link-item" style="padding: 24px; border: 1px solid #e5e7eb; border-radius: 8px;">
                    <h3>GitHub Discussions</h3>
                    <p>Propose features and discuss the future of the product with the core team.</p>
                    <a href="#" style="display: inline-block; margin-top: 12px; font-weight: 500;">View Discussions →</a>
                </div>
                 <div class="link-item" style="padding: 24px; border: 1px solid #e5e7eb; border-radius: 8px;">
                    <h3>Twitter / X</h3>
                    <p>Follow us for quick updates, tips, and behind-the-scenes content.</p>
                    <a href="#" style="display: inline-block; margin-top: 12px; font-weight: 500;">Follow @synapse →</a>
                </div>
            </div>
        """
    },
    "resources/status.html": {
        "title": "System Status",
        "subtitle": "Real-time performance information.",
        "content": """
            <div class="status-indicator" style="background: #f0fdf4; border: 1px solid #bbf7d0; color: #15803d; padding: 16px; border-radius: 8px; display: flex; align-items: center; gap: 12px; margin-bottom: 40px;">
                <span class="status-dot green" style="width: 12px; height: 12px; background: #22c55e; border-radius: 50%;"></span>
                <strong>All Systems Operational</strong>
            </div>
            
            <div class="status-grid" style="display: grid; gap: 16px;">
                <div class="status-item" style="display: flex; justify-content: space-between; padding: 16px; border: 1px solid #e5e7eb; border-radius: 6px;">
                    <span>API v1</span>
                    <span class="status-ok" style="color: #22c55e;">Operational</span>
                </div>
                 <div class="status-item" style="display: flex; justify-content: space-between; padding: 16px; border: 1px solid #e5e7eb; border-radius: 6px;">
                    <span>Web Application</span>
                    <span class="status-ok" style="color: #22c55e;">Operational</span>
                </div>
                 <div class="status-item" style="display: flex; justify-content: space-between; padding: 16px; border: 1px solid #e5e7eb; border-radius: 6px;">
                    <span>Notification Service</span>
                    <span class="status-ok" style="color: #22c55e;">Operational</span>
                </div>
                <div class="status-item" style="display: flex; justify-content: space-between; padding: 16px; border: 1px solid #e5e7eb; border-radius: 6px;">
                    <span>Search Engine</span>
                    <span class="status-ok" style="color: #22c55e;">Operational</span>
                </div>
                <div class="status-item" style="display: flex; justify-content: space-between; padding: 16px; border: 1px solid #e5e7eb; border-radius: 6px;">
                    <span>Third-party Integrations</span>
                    <span class="status-ok" style="color: #22c55e;">Operational</span>
                </div>
            </div>
            
            <p style="margin-top: 40px; color: #6b7280; font-size: 0.9em;">Last updated: Just now</p>
        """
    },
    "resources/changelog.html": {
        "title": "Changelog",
        "subtitle": "New updates and improvements to Synapse.",
        "content": """
            <div class="changelog-list">
                <div class="changelog-entry" style="margin-bottom: 60px;">
                    <div class="changelog-header" style="display: flex; align-items: baseline; gap: 16px; margin-bottom: 16px;">
                        <h3 style="margin: 0;">v2.4.0 - Custom Workflows</h3>
                        <span class="date" style="color: #6b7280;">Jan 12, 2024</span>
                    </div>
                    <p>You can now define custom states for your issues per team. This is a huge request from our community and we are excited to ship it.</p>
                    <ul>
                         <li>Added support for custom workflow states per team.</li>
                         <li>New "Triage" state for untagged issues.</li>
                         <li>Updated API to support state management.</li>
                    </ul>
                </div>

                 <div class="changelog-entry" style="margin-bottom: 60px;">
                    <div class="changelog-header" style="display: flex; align-items: baseline; gap: 16px; margin-bottom: 16px;">
                        <h3 style="margin: 0;">v2.3.0 - Dark Mode 2.0</h3>
                        <span class="date" style="color: #6b7280;">Dec 15, 2023</span>
                    </div>
                    <p>A fresh new look for night owls. We've completely redesigned our dark theme for better contrast and readability.</p>
                    <ul>
                         <li>New high-contrast dark theme mode.</li>
                         <li>Automatic system theme detection.</li>
                         <li>Fixed various contrast issues in the sidebar.</li>
                    </ul>
                </div>

                 <div class="changelog-entry" style="margin-bottom: 60px;">
                    <div class="changelog-header" style="display: flex; align-items: baseline; gap: 16px; margin-bottom: 16px;">
                        <h3 style="margin: 0;">v2.2.0 - Bi-directional GitHub Sync</h3>
                        <span class="date" style="color: #6b7280;">Nov 30, 2023</span>
                    </div>
                    <p>We've rebuilt our GitHub integration from the ground up to support fully bi-directional syncing.</p>
                    <ul>
                         <li>Status updates in Synapse now reflect on GitHub PRs.</li>
                         <li>Closing an issue in Synapse closes it in GitHub (optional).</li>
                         <li>Support for multiple repositories per project.</li>
                    </ul>
                </div>
            </div>
        """
    },
    "resources/roadmap.html": {
        "title": "Public Roadmap",
        "subtitle": "See what we're working on next.",
        "content": """
            <p>We build in public. This roadmap shows our high-level plans for the next few quarters. Items are subject to change based on user feedback.</p>
            
             <div class="roadmap-section" style="margin-top: 40px;">
                <h3 style="border-bottom: 2px solid #22c55e; display: inline-block; padding-bottom: 8px;">Q1 2024 (In Progress)</h3>
                <ul style="margin-top: 16px;">
                    <li><strong>Mobile App Redesign:</strong> A completely new iOS and Android experience.</li>
                    <li><strong>SAML SSO for Enterprise:</strong> Improved security for large organizations.</li>
                    <li><strong>Zapier Integration V2:</strong> More triggers and actions.</li>
                    <li><strong>Rich Text Editor Upgrade:</strong> Better support for tables and embeds.</li>
                </ul>
            </div>

            <div class="roadmap-section" style="margin-top: 40px;">
                <h3 style="border-bottom: 2px solid #eab308; display: inline-block; padding-bottom: 8px;">Q2 2024 (Planned)</h3>
                <ul style="margin-top: 16px;">
                    <li><strong>Gantt Charts:</strong> A new view for waterfall planning.</li>
                    <li><strong>Resource Planning:</strong> Manage team capacity and workload.</li>
                    <li><strong>Public API V1:</strong> A stable, documented API for everyone.</li>
                    <li><strong>Guest Access:</strong> Invite freelancers and clients with limited permissions.</li>
                </ul>
            </div>
            
             <div class="roadmap-section" style="margin-top: 40px;">
                <h3 style="border-bottom: 2px solid #3b82f6; display: inline-block; padding-bottom: 8px;">Future Ideas</h3>
                <ul style="margin-top: 16px;">
                    <li><strong>AI Assistant:</strong> Automated issue triage and writing assistance.</li>
                    <li><strong>Time Tracking:</strong> Built-in time tracking for tasks.</li>
                    <li><strong>Reporting Center:</strong> Advanced analytics and exportable reports.</li>
                </ul>
            </div>
        """
    }
}

# Template parts extracted from index.html (simplified/adapted)
HTML_HEADER_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} - Synapse</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="{css_path}">
    <style>
        /* Additional styles for content pages */
        .page-header {{
            padding: 120px 0 60px;
            text-align: center;
            background: linear-gradient(180deg, rgba(255,255,255,0) 0%, rgba(243,244,246,0.5) 100%);
        }}
        .page-title {{
            font-size: 3rem;
            font-weight: 800;
            letter-spacing: -0.02em;
            margin-bottom: 1rem;
            color: #111827;
        }}
        .page-subtitle {{
            font-size: 1.25rem;
            color: #6b7280;
            max-width: 600px;
            margin: 0 auto;
        }}
        .page-content {{
            max-width: 800px;
            margin: 0 auto 100px;
            padding: 0 24px;
            line-height: 1.6;
            color: #374151;
        }}
        .page-content h2 {{
            font-size: 2rem;
            font-weight: 700;
            margin: 3rem 0 1.5rem;
            color: #111827;
        }}
        .page-content h3 {{
            font-size: 1.5rem;
            font-weight: 600;
            margin: 2rem 0 1rem;
            color: #111827;
        }}
        .page-content p {{
            margin-bottom: 1rem;
        }}
        .page-content ul {{
            margin-bottom: 1.5rem;
            padding-left: 1.5rem;
        }}
        .page-content li {{
            margin-bottom: 0.5rem;
        }}
        /* Table styles for pricing */
        table {{
            width: 100%;
            border-collapse: collapse;
            margin: 2rem 0;
            font-size: 15px;
        }}
        th, td {{
            text-align: left;
            padding: 16px;
            border-bottom: 1px solid #e5e7eb;
        }}
        th {{
            font-weight: 600;
            color: #111827;
            background: #f9fafb;
        }}
        /* Job list styles */
        .job-item {{
            border: 1px solid #e5e7eb;
            border-radius: 8px;
            padding: 1.5rem;
            margin-bottom: 1rem;
            transition: all 0.2s;
        }}
        .job-item:hover {{
            border-color: #0051ff;
            background: #f9fafb;
        }}
        .job-item h4 {{
            margin: 0 0 0.5rem;
            color: #111827;
            font-size: 1.1rem;
        }}
        .job-item p {{
            margin: 0;
            color: #6b7280;
        }}
        
        .content-block {{
            margin-bottom: 40px;
        }}
        
        blockquote {{
            border-left: 4px solid #0051ff;
            padding-left: 16px;
            margin: 24px 0;
            font-style: italic;
            color: #4b5563;
            background: #f9fafb;
            padding: 16px;
            border-radius: 0 8px 8px 0;
        }}
    </style>
</head>
<body>
    <!-- Navigation -->
    <nav class="nav">
        <div class="nav-container">
            <a href="{root_path}index.html" class="nav-logo">
                <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                    <polygon points="12 2 22 8.5 22 15.5 12 22 2 15.5 2 8.5 12 2" />
                    <line x1="12" y1="22" x2="12" y2="15.5" />
                    <polyline points="22,8.5 12,15.5 2,8.5" />
                    <polyline points="2,15.5 12,8.5 22,15.5" />
                    <line x1="12" y1="2" x2="12" y2="8.5" />
                </svg>
                Synapse
            </a>
            <div class="nav-links">
                <a href="{root_path}features.html">Features</a>
                <a href="{root_path}pricing.html">Pricing</a>
                <a href="{root_path}integrations.html">Integrations</a>
                <a href="{root_path}index.html#faq">FAQ</a>
                <a href="{root_path}docs/index.html">Docs</a>
            </div>
            <div class="nav-actions">
                <a href="#" class="nav-link-muted">Log in</a>
                <a href="#" class="btn btn-primary">Start free trial</a>
            </div>
        </div>
    </nav>

    <header class="page-header">
        <div class="container">
            <h1 class="page-title">{title}</h1>
            <p class="page-subtitle">{subtitle}</p>
        </div>
    </header>

    <main class="page-content">
        {content}
    </main>
"""

HTML_FOOTER_TEMPLATE = """    <!-- Footer -->
    <footer class="footer">
        <div class="container">
            <div class="footer-grid">
                <div class="footer-brand">
                    <a href="{root_path}index.html" class="footer-logo">
                        <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor"
                            stroke-width="2">
                            <polygon points="12 2 22 8.5 22 15.5 12 22 2 15.5 2 8.5 12 2" />
                            <line x1="12" y1="22" x2="12" y2="15.5" />
                            <polyline points="22,8.5 12,15.5 2,8.5" />
                            <polyline points="2,15.5 12,8.5 22,15.5" />
                            <line x1="12" y1="2" x2="12" y2="8.5" />
                        </svg>
                        Synapse
                    </a>
                    <p class="footer-tagline">Modern project management for development teams.</p>
                </div>
                <div class="footer-links">
                    <div class="footer-column">
                        <h4 class="footer-heading">Product</h4>
                        <ul>
                            <li><a href="{root_path}features.html">Features</a></li>
                            <li><a href="{root_path}pricing.html">Pricing</a></li>
                            <li><a href="{root_path}integrations.html">Integrations</a></li>
                            <li><a href="{root_path}resources/changelog.html">Changelog</a></li>
                            <li><a href="{root_path}resources/roadmap.html">Roadmap</a></li>
                        </ul>
                    </div>
                    <div class="footer-column">
                        <h4 class="footer-heading">Company</h4>
                        <ul>
                            <li><a href="{root_path}company/about.html">About</a></li>
                            <li><a href="{root_path}resources/blog.html">Blog</a></li>
                            <li><a href="{root_path}company/careers.html">Careers</a></li>
                            <li><a href="{root_path}company/press.html">Press</a></li>
                        </ul>
                    </div>
                    <div class="footer-column">
                        <h4 class="footer-heading">Resources</h4>
                        <ul>
                            <li><a href="{root_path}docs/index.html">Documentation</a></li>
                            <li><a href="{root_path}docs/api.html">API Reference</a></li>
                            <li><a href="{root_path}resources/community.html">Community</a></li>
                            <li><a href="{root_path}resources/status.html">Status</a></li>
                        </ul>
                    </div>
                    <div class="footer-column">
                        <h4 class="footer-heading">Legal</h4>
                        <ul>
                            <li><a href="{root_path}legal/privacy.html">Privacy</a></li>
                            <li><a href="{root_path}legal/terms.html">Terms</a></li>
                            <li><a href="{root_path}legal/security.html">Security</a></li>
                            <li><a href="{root_path}legal/dpa.html">DPA</a></li>
                        </ul>
                    </div>
                </div>
            </div>
            <div class="footer-bottom">
                <p>© 2024 Synapse, Inc. All rights reserved.</p>
                <div class="footer-social">
                    <a href="#" aria-label="Twitter">
                        <svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor">
                            <path
                                d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z" />
                        </svg>
                    </a>
                    <a href="#" aria-label="GitHub">
                        <svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor">
                            <path
                                d="M12 0c-6.626 0-12 5.373-12 12 0 5.302 3.438 9.8 8.207 11.387.599.111.793-.261.793-.577v-2.234c-3.338.726-4.033-1.416-4.033-1.416-.546-1.387-1.333-1.756-1.333-1.756-1.089-.745.083-.729.083-.729 1.205.084 1.839 1.237 1.839 1.237 1.07 1.834 2.807 1.304 3.492.997.107-.775.418-1.305.762-1.604-2.665-.305-5.467-1.334-5.467-5.931 0-1.311.469-2.381 1.236-3.221-.124-.303-.535-1.524.117-3.176 0 0 1.008-.322 3.301 1.23.957-.266 1.983-.399 3.003-.404 1.02.005 2.047.138 3.006.404 2.291-1.552 3.297-1.23 3.297-1.23.653 1.653.242 2.874.118 3.176.77.84 1.235 1.911 1.235 3.221 0 4.609-2.807 5.624-5.479 5.921.43.372.823 1.102.823 2.222v3.293c0 .319.192.694.801.576 4.765-1.589 8.199-6.086 8.199-11.386 0-6.627-5.373-12-12-12z" />
                        </svg>
                    </a>
                    <a href="#" aria-label="Discord">
                        <svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor">
                            <path
                                d="M20.317 4.3698a19.7913 19.7913 0 00-4.8851-1.5152.0741.0741 0 00-.0785.0371c-.211.3753-.4447.8648-.6083 1.2495-1.8447-.2762-3.68-.2762-5.4868 0-.1636-.3933-.4058-.8742-.6177-1.2495a.077.077 0 00-.0785-.037 19.7363 19.7363 0 00-4.8852 1.515.0699.0699 0 00-.0321.0277C.5334 9.0458-.319 13.5799.0992 18.0578a.0824.0824 0 00.0312.0561c2.0528 1.5076 4.0413 2.4228 5.9929 3.0294a.0777.0777 0 00.0842-.0276c.4616-.6304.8731-1.2952 1.226-1.9942a.076.076 0 00-.0416-.1057c-.6528-.2476-1.2743-.5495-1.8722-.8923a.077.077 0 01-.0076-.1277c.1258-.0943.2517-.1923.3718-.2914a.0743.0743 0 01.0776-.0105c3.9278 1.7933 8.18 1.7933 12.0614 0a.0739.0739 0 01.0785.0095c.1202.099.246.1981.3728.2924a.077.077 0 01-.0066.1276 12.2986 12.2986 0 01-1.873.8914.0766.0766 0 00-.0407.1067c.3604.698.7719 1.3628 1.225 1.9932a.076.076 0 00.0842.0286c1.961-.6067 3.9495-1.5219 6.0023-3.0294a.077.077 0 00.0313-.0552c.5004-5.177-.8382-9.6739-3.5485-13.6604a.061.061 0 00-.0312-.0286zM8.02 15.3312c-1.1825 0-2.1569-1.0857-2.1569-2.419 0-1.3332.9555-2.4189 2.157-2.4189 1.2108 0 2.1757 1.0952 2.1568 2.419 0 1.3332-.9555 2.4189-2.1569 2.4189zm7.9748 0c-1.1825 0-2.1569-1.0857-2.1569-2.419 0-1.3332.9554-2.4189 2.1569-2.4189 1.2108 0 2.1757 1.0952 2.1568 2.419 0 1.3332-.946 2.4189-2.1568 2.4189Z" />
                        </svg>
                    </a>
                </div>
            </div>
        </div>
    </footer>
    <script src="https://lawa-chatbot-widget.netlify.app/chatbot-widget.js"
        data-api-key="cb_xYhGuCa8AEU-z9acGfUcV4cYvg4HeAv0wRJWQxojL04" data-api-base="wss://chat.lawa.app"
        data-api-url="https://chat.lawa.app" data-chatbot-name="Synapse Assistant" data-theme="light"
        data-position="bottom-right" data-primary-color="#0051ff" data-text-color="#ffffff"
        data-greeting="Hello! How can I help you today?" data-placeholder="Type your message..."
        data-chatbot-tone="friendly" data-response-length="balanced" data-language="en"
        data-enable-typing-indicator="true" data-enable-sound-notifications="false" data-max-retries="3"
        data-reconnect-delay="2000" async>
    </script>
</body>
</html>
"""

def generate_pages():
    for rel_path, data in pages.items():
        # Determine depth to calculate relative paths back to root
        depth = rel_path.count('/')
        root_path = "../" * depth if depth > 0 else "./"
        css_path = f"{root_path}styles.css"
        
        # Assemble content
        html_content = HTML_HEADER_TEMPLATE.format(
            title=data['title'],
            subtitle=data['subtitle'],
            content=data['content'],
            css_path=css_path,
            root_path=root_path
        ) + HTML_FOOTER_TEMPLATE.format(
            root_path=root_path
        )
        
        # Write to file
        full_path = os.path.join(BASE_DIR, rel_path)
        os.makedirs(os.path.dirname(full_path), exist_ok=True)
        
        with open(full_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        print(f"Generated {rel_path} with expanded content.")

if __name__ == "__main__":
    generate_pages()
