<div align="center">
  <h1>URL Extractor</h1>
  <p><b>A robust command-line utility for advanced web path extraction and structural analysis. Providing intelligent insights to genuinely help developers.</b></p>

  <a href="https://www.python.org/">
    <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  </a>
  <img src="https://img.shields.io/badge/Dependencies-Requests%20%7C%20BS4-4B8BBE?style=for-the-badge" alt="Dependencies">
  <img src="https://img.shields.io/badge/License-MIT-success?style=for-the-badge" alt="License">
</div>

<hr>

<h2>&#x2756; Overview</h2>
<p><b>#Abo7amdan</b> is a highly efficient command-line interface (CLI) tool engineered for developers, security researchers, and data analysts. It provides rapid, automated extraction of fully qualified URLs and absolute paths (<code>href</code> and <code>src</code> attributes) from target web environments. The tool operates in a continuous loop, allowing for uninterrupted reconnaissance and data gathering.</p>

<h2>&#x2756; Core Capabilities</h2>
<ul>
  <li><b>Continuous Execution Interface:</b> Operates in a persistent terminal session for sequential scanning without script re-initialization.</li>
  <li><b>Intelligent Path Resolution:</b> Automatically normalizes and constructs fully qualified URLs from relative paths and structural assets.</li>
  <li><b>Automated Deduplication:</b> Utilizes strict data structures to ensure output contains only unique, non-redundant endpoints.</li>
  <li><b>Resilient Exception Handling:</b> Implements robust error trapping for connection timeouts, malformed URIs, and keyboard interrupts to maintain application stability.</li>
</ul>

<hr>

<h2>&#x2756; System Requirements &amp; Installation</h2>

<h3>1. Clone the Repository</h3>
<pre><code>git clone https://github.com/t8pr/abo7amdan-extractor.git
cd abo7amdan-extractor</code></pre>

<h3>2. Install Dependencies</h3>
<p>Ensure Python 3.x is installed on your environment, then execute:</p>
<pre><code>pip install requests beautifulsoup4</code></pre>

<hr>

<h2>&#x2756; Operational Usage</h2>
<p>Initialize the tool via the command line:</p>
<pre><code>python app.py</code></pre>

<p>Upon initialization, the interactive prompt will accept target URIs:</p>
<pre><code>[#Abo7amdan] Enter Target URL &raquo; https://example.com</code></pre>

<p><b>Execution Controls:</b></p>
<ul>
  <li>Input <code>exit</code>, <code>quit</code>, or utilize <code>Ctrl+C</code> to terminate the process safely.</li>
</ul>

<hr>

<h2>&#x2756; Legal Disclaimer</h2>
<p>This utility is provided exclusively for educational purposes, authorized security auditing, and legitimate data research. Users are strictly responsible for ensuring they possess explicit authorization before scanning or extracting data from any target infrastructure. The author assumes no liability for the misuse of this software.</p>

<br>

<div align="center">
  <p><sub>Developed by <b>Abo7amdan</b> (<a href="https://github.com/t8pr">@t8pr</a>)</sub></p>
</div>
