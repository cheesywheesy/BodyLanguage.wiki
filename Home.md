``From Vamhub

This plugin aims to simulate real life reactions to the things you do to your model. It will be highly configurable and provide lots of features that could be used to drive your scene with. You need version [1.20.77.13](https://www.patreon.com/posts/1-20-77-13-75307222) or higher.

This is not intended to run alongside with VAMMoan or other bulgers for the belly. You can mix and match, but you have to decide which moans/sex slaps/bulging you want by disabling either one or the other.

BodyLanguage consists of the following plugins. 

* [FillMeUp](https://github.com/cheesywheesy/BodyLanguage/wiki/Overview-and-short-description)
* [PoseMe](https://github.com/cheesywheesy/BodyLanguage/wiki/PoseMe)
* [ReadMyLips](https://github.com/cheesywheesy/BodyLanguage/wiki/ReadMyLips)
* [TouchMe](https://github.com/cheesywheesy/BodyLanguage/wiki/TouchMe)
* [WatchMe](https://github.com/cheesywheesy/BodyLanguage/wiki/WatchMe)


Math: `

\documentclass[12pt,a4paper]{scrartcl}
\usepackage{radAxis}
\usepackage{pgfplots}
\usepackage{setspace}
\usepackage{tikz}
\usepackage{ziffer}
\usepackage{graphicx}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage{etoolbox}
\usepackage{tensor}
\usepackage{math tools}
\usepackage{framed}
\usepackage{paralist}
\usepackage{lscape}
\usepackage{picinpar}
\usepackage{ulem}
%\usepackage{euler}
\usepackage{multirow}
\usepackage{pifont}
\usepackage{comment}
\usepackage{a4wide}
\usepackage{german}
\usepackage[utf8]{inputenc} %Damit man ohne Probleme äöü eingeben kann
\usepackage{graphicx}
\usepackage{float}
\usepackage{rotating}
\usepackage{fancyhdr}
\usepackage{fancybox}
\usepackage{eso-pic} %% AddtoShipPicture nutzen
\usepackage{array}
%\usepackage[nolineno,norules]{lgrind} % Programmcode feingemacht
\usepackage{amsmath,amssymb}
\usepackage{amscd}
\usepackage{latexsym}
\usepackage{tabularx}
\usepackage{makeidx}
\usepackage{marvosym} % Euro-Symbol einfügen
\usepackage{hhline} %% Tabellen schoen machen
\usepackage{moreverb} %% verbatim Umgebung nutzen koennen
\usepackage[all]{xy} %% xy-pic Umgebung fuer einfache Bilder
\usepackage[pdftex]{thumbpdf}
\usepackage{color}
\usepackage{colortbl}
\usepackage{wrapfig}  % ähnlich wie floatfig
\usepackage{longtable} %lange Tabellen über mehrere Seiten erstellen
\usepackage{calc}
\usepackage{colortbl}
\usepackage{eurosym}
\usepackage{multienum}
\usepackage{enumerate}
\usepackage{rotating}
\usepackage{bm}
\usepackage{array,booktabs}
\usepackage[inline]{enumitem}
%\usepackage[top=2cm,hmargin=2.2cm,paperwidth=21cm,paperheight=14.85cm]{geometry}
\usetikzlibrary{arrows,decorations.pathmorphing}
\usepackage{tikz}
\usetikzlibrary{decorations.pathreplacing,}
\tikzset{photon/.style={decorate, decoration=snake}}
\usepackage[a4paper, top=1.5cm, bottom=1.5cm, left=1.4cm, right=2.5cm]{geometry}

\newcounter{punkte}
% Liste redefinieren für a), b), c), ...
\renewcommand{\regularlisti}{\setcounter{multienumi}{0}%
\renewcommand{\labelenumi}
{\addtocounter{multienumi}{1}\alph{multienumi})}}
\newcommand{\Punkte}{}

\newcommand\ml[1]{\begingroup\color{blue}#1\endgroup}
\newcommand\tl[1]{\begin{center}\begingroup\color{blue}#1\endgroup\end{center}}

\newcommand{\itm}[1]{\item{\pkte{#1}}}

\newcommand{\pkte}[1]{\noindent\marginpar[Links]{\fbox{\hspace{0.7cm}/#1\addtocounter{punkte}{#1}}}}
% bei mehrseitigen SA \marginpar[Links]
\newcommand{\gpkte}{\noindent\marginparsep-1mm\marginpar{\raisebox{-4ex}{\fbox{\hspace{6ex}/\thepunkte}}}}

\newenvironment{Aufgabe}[1][0]{%
\refstepcounter{paragraph}

\paragraph{Aufgabe \arabic{paragraph}} \if{#1=0}  \else{\pkte{#1}} \fi
}

\newenvironment{Aufgabe*}{%
\refstepcounter{paragraph}

\paragraph{Aufgabe \arabic{paragraph}}
}


\newcommand{\A}[2][0]
{ 
	\paragraph{Aufgabe \arabic{paragraph}}
	\refstepcounter{paragraph} \textbf{#2}
	\ifthenelse{\equal{#1}{0}}{}{\pkte{#1}}
	\mbox{}\\
}

\newcommand{\GW}[1][0]
{ 
	\paragraph{Grundwissen \arabic{paragraph}}
	\refstepcounter{paragraph}
	\ifthenelse{\equal{#1}{0}}{}{\pkte{#1}}
	\mbox{}\\
}

\newcommand{\liniert}[2][0.7cm]{ 
  \begin{tikzpicture}[darkgray]
  \path[use as bounding box](0,0)rectangle(\linewidth,-#2*#1-0.5\pgflinewidth); 
   \foreach \n in {1,...,#2}\draw(0 ,-#1*\n )--(\linewidth,-#1*\n ); 
  \end{tikzpicture}}

\newcommand\kariert[2][0.5cm]{% 
   \begin{tikzpicture}[gray,step=#1]
     \pgfmathtruncatemacro\anzahl{(\linewidth-\pgflinewidth)/#1} % maximale Anzahl Kästchen pro Zeile
     \draw (0,0) rectangle (\anzahl*#1,#2*#1) (0,0) grid (\anzahl*#1,#2*#1);
   \end{tikzpicture} 
}

\newbool{solution}
%\booltrue{solution}
\newcommand\Luecke[2]{%
  \makebox[#1]{\hrulefill\ifbool{solution}{\makebox[0pt][c]{\textcolor{blue}{#2}}}{}\hrulefill}} 
  
\newcommand{\sol}[1]{\ifthenelse{\boolean{solution}}
{\textcolor{blue}{#1}}
{\begin{minipage}[t][\heightof{#1}][t]{\widthof{#1}}\end{minipage}}
}

\newcommand{\soltik}[1]{\ifthenelse{\boolean{solution}}
{#1}{}}  

\newcommand{\solk}[2][0]{\ifthenelse{\boolean{solution}}{\fbox{\begin{minipage}[t][\heightof{\kariert{#1}}][t]{\widthof{\kariert{#1}}}
\textcolor{blue}{#2}
\end{minipage}}}{\kariert{#1}}}

\renewcommand{\c}{\textcolor{red}{\,\,\checkmark}}
\newcommand{\hc}{\textcolor{red}{\cdot}}

\newcommand{\rahmen}[1]{\fbox{\parbox{\linewidth}{\vspace{2mm}#1}}\\}

\newcommand{\kasten}{\noindent
\begin{tikzpicture}
\draw(0,0)rectangle(1,1);
\end{tikzpicture}
\noindent
}

\pgfkeys{/pgfplots/Axis Style/.style={
    width=13.5cm, height=5cm,
    axis x line=center, 
    axis y line=middle, 
    samples=100,
    ymin=-1.7, ymax=1.5,
    xmin=-7.0, xmax=7.0,
    domain=-2*pi:2*pi
}}

\newcommand*\circled[1]{\tikz[baseline=(char.base)]{
            \node[shape=circle,draw,inner sep=2pt] (char) {#1};}}

\newcolumntype{Y}{>{\centering\arraybackslash}X}
\newcolumntype{C}[1]{>{\centering}m{#1}}
\newcolumntype{P}[1]{>{\centering}p{#1}}

\pagestyle{empty}
\begin{document}
\renewcommand{\arraystretch}{1.5}


\parindent 0pt

\title{1. Stegreifaufgabe aus der Mathematik}
\date{28. September 2018}
\author{Klasse 8D}

\begin{minipage}{.5\textwidth}
\begin{flushleft}
\end{flushleft}
\end{minipage}
\begin{minipage}{.5\textwidth}
\begin{flushright}
\end{flushright}
\end{minipage}

\begin{minipage}{\textwidth}
\fbox{\parbox{\linewidth}{\vspace{2mm}
\centering \textbf{\large{1. Test aus der Mathematik}}
}}
\end{minipage}
\begin{tabular}{|c||c|c|c|}
\hline
16.10.2020 & Q12m3 & Name:\makebox[8.46cm]{\sol{Erwartungshorizont}} & Punkte:\makebox[1.3cm]{}\\
\hline
\end{tabular}

\A[4]{}
Geben Sie jeweils eine Stammfunktion an.
\renewcommand{\arraystretch}{2.5}
\begin{center}
\begin{tabular}{|c|c|}
\hline 
$\bm{f(x)}$ & \hspace{6cm}$\bm{F(x)}$\hspace{6cm} \\ 
\hline 
$2+6x^2$ & \sol{$2x+2x^3$} \\ 
\hline 
$x^{-\frac{3}{4}}$ & \sol{$4x^{-\frac{1}{4}}$} \\ 
\hline
$(0,5x-4)^5$ & \sol{$\frac{1}{3}(0,5x-4)^6$} \\ 
\hline  
$\dfrac{2x^2}{x^3-2}$ & \sol{$\frac{2}{3}\ln|x^3-2|$} \\ 
\hline 
\end{tabular} 
\end{center}

\A[4]{}
Bestimmen Sie alle Werte für $k$, sodass eine wahre Aussage entsteht.
\begin{align*}
\int_0^k(1-kx)\mathop{dx}=0
\end{align*}
\solk[12]{
\begin{align*}
0&=\int_0^k(1-kx)\mathop{dx}\\
0&=x-\frac{1}{2}kx^2\big|_0^k\c\\
0&=k-\frac{1}{2}k^3\c\\
0&=k(1-\frac{1}{2}k^2)\c\\
k_1&=0; k_{2/3}=\pm\sqrt{2}\c
\end{align*}
}
\A[3]{}
Berechnen Sie das uneigentliche Integral $\int_0^\infty e^{-2x}\mathop{dx}$.\\
\solk[10]{
\begin{align*}
\int_0^\infty e^{-2x}\mathop{dx}&
=\lim_{a\rightarrow\infty}\int_0^a e^{-2x}\mathop{dx}\\
&=\lim_{a\rightarrow\infty}\big[-\frac{1}{2}e^{-2x}\big]_0^a\c\\
&=\lim_{a\rightarrow\infty}(-\frac{1}{2}e^{-2a}+\frac{1}{2})\c\\
&=\frac{1}{2}\c
\end{align*}
}
\newpage
\A[0]{}
Gegeben sind die Funktionen $f$ und $F$ mit:
\begin{align*}
f&: x\mapsto f(x)=x^2e^x\\
F&: x\mapsto F(x)=e^x(x^2-2x+2)
\end{align*}
\begin{enumerate}[label=\alph*)]
\itm{2}Weisen Sie rechnerisch nach, dass $F$ eine Stammfunktion von $f$ ist.\\
\solk[10]{
\begin{align*}
F'(x)&=e^x(x^2-2x+2)+e^x(2x-2)\c\\
&=x^2e^x\c
\end{align*}
}
\itm{4}Die Abbildung zeigt den Graphen der Funktion
\begin{align*}
g: x\mapsto g(x)=f(x)-e.
\end{align*}
Zeigen Sie, dass das grau markierte Flächenstück den Flächeninhalt $A=2$ besitzt.
\vspace{0pt}
\begin{minipage}[t]{.4\linewidth}
\begin{center}
\begin{tikzpicture}[scale=.7]
\begin{axis}[
    axis background/.style={fill=white},
    axis x line=center, 
    axis y line=middle,
    ymin=-3, ymax=4.5,
    xmin=-5, xmax=2.5,
    x=1cm,
    y=1cm,
    grid=both,
    axis line style={latex-latex},
    /pgf/number format/.cd,
    %use comma,
    1000 sep = {\,},
    ticklabel style={/pgf/number format/fixed},
    %xticklabel style={font=\small}, 
    scaled ticks=false,
    minor y tick num=1,
    minor x tick num=1,
    xlabel style={at={(ticklabel* cs:1)},anchor=north},xlabel=\small{$x$},
    ylabel style={at={(ticklabel* cs:1)},anchor=east},ylabel=\small{$y$},
    axis line style={->}
]
\addplot[black,mark=none,samples=100,domain=-5:2.5] {x^2*e^x-e};-\addplot[black,fill=black, fill opacity=.2,mark=none,samples=100,domain=0:1] {x^2*e^x-e}\closedcycle;
\draw(axis cs: 1.7,3)node{$G_g$};
\draw[black](axis cs: .4,-1)node{$A$};
\end{axis}
\end{tikzpicture}
\end{center}
\end{minipage}
\vspace{0pt}
\begin{minipage}[t]{.6\linewidth}
\kariert{11}
\end{minipage}
\solk[15]{
\begin{align*}
\int_0^1g(x)\mathop{dx}&=\int_0^1(x^2e^x-e)\mathop{dx}\\
&=F(x)+ex\big|_0^1\c\\
&=F(1)+e-(F(0)-0)\c\\
&=-2\c\\
\Rightarrow& A=|-2|=2\c
\end{align*}
}
\newpage
\itm{3}Wir betrachten nun die Integralfunktion $I_0$ mit
\begin{align*}
I_0(x)=\int_0^xg(t)\mathop{dt}=\int_0^x(t^2e^t-e)\mathop{dt}.
\end{align*}
Entscheiden Sie, welcher der abgebildeten Graphen zur Integralfunktion $I_0$ gehört, indem Sie für jeden der übrigen Graphen ein Argument angeben, weshalb er nicht infrage kommt.
\begin{minipage}{.25\linewidth}
\begin{center}
\begin{tikzpicture}[scale=.7]
\begin{axis}[
    axis background/.style={fill=white},
    axis x line=center, 
    axis y line=middle,
    ymin=-4, ymax=4.5,
    xmin=-1.5, xmax=2.5,
    x=1cm,
    y=1cm,
    grid=both,
    axis line style={latex-latex},
    /pgf/number format/.cd,
    %use comma,
    1000 sep = {\,},
    ticklabel style={/pgf/number format/fixed},
    %xticklabel style={font=\small}, 
    scaled ticks=false,
    minor y tick num=1,
    minor x tick num=1,
    xlabel style={at={(ticklabel* cs:1)},anchor=north},xlabel=\small{$x$},
    ylabel style={at={(ticklabel* cs:1)},anchor=east},ylabel=\small{$y$},
    axis line style={->}
]
\addplot[black,mark=none,samples=100,domain=-2.5:2.5] {-e^x*(x^2-2*x+2)+e*x+2};
\end{axis}
\end{tikzpicture}
\end{center}
\end{minipage}
\begin{minipage}{.25\linewidth}
\begin{center}
\begin{tikzpicture}[scale=.7]
\begin{axis}[
    axis background/.style={fill=white},
    axis x line=center, 
    axis y line=middle,
    ymin=-4, ymax=4.5,
    xmin=-1.5, xmax=2.5,
    x=1cm,
    y=1cm,
    grid=both,
    axis line style={latex-latex},
    /pgf/number format/.cd,
    %use comma,
    1000 sep = {\,},
    ticklabel style={/pgf/number format/fixed},
    %xticklabel style={font=\small}, 
    scaled ticks=false,
    minor y tick num=1,
    minor x tick num=1,
    xlabel style={at={(ticklabel* cs:1)},anchor=north},xlabel=\small{$x$},
    ylabel style={at={(ticklabel* cs:1)},anchor=east},ylabel=\small{$y$},
    axis line style={->}
]
\addplot[black,mark=none,samples=100,domain=-2.5:2.5] {e^x*(x^2-2*x+2)-e*x-2};
\end{axis}
\end{tikzpicture}
\end{center}
\end{minipage}
\begin{minipage}{.25\linewidth}
\begin{center}
\begin{tikzpicture}[scale=.7]
\begin{axis}[
    axis background/.style={fill=white},
    axis x line=center, 
    axis y line=middle,
    ymin=-4, ymax=4.5,
    xmin=-1.5, xmax=2.5,
    x=1cm,
    y=1cm,
    grid=both,
    axis line style={latex-latex},
    /pgf/number format/.cd,
    %use comma,
    1000 sep = {\,},
    ticklabel style={/pgf/number format/fixed},
    %xticklabel style={font=\small}, 
    scaled ticks=false,
    minor y tick num=1,
    minor x tick num=1,
    xlabel style={at={(ticklabel* cs:1)},anchor=north},xlabel=\small{$x$},
    ylabel style={at={(ticklabel* cs:1)},anchor=east},ylabel=\small{$y$},
    axis line style={->}
]
\addplot[black,mark=none,samples=100,domain=-2.5:2.5] {1.75*e^x*(x^2-2*x+2)-1.75*e*x-1.75*2};
\end{axis}
\end{tikzpicture}
\end{center}
\end{minipage}
\begin{minipage}{.25\linewidth}
\begin{center}
\begin{tikzpicture}[scale=.7]
\begin{axis}[
    axis background/.style={fill=white},
    axis x line=center, 
    axis y line=middle,
    ymin=-4, ymax=4.5,
    xmin=-1.5, xmax=2.5,
    x=1cm,
    y=1cm,
    grid=both,
    axis line style={latex-latex},
    /pgf/number format/.cd,
    %use comma,
    1000 sep = {\,},
    ticklabel style={/pgf/number format/fixed},
    %xticklabel style={font=\small}, 
    scaled ticks=false,
    minor y tick num=1,
    minor x tick num=1,
    xlabel style={at={(ticklabel* cs:1)},anchor=north},xlabel=\small{$x$},
    ylabel style={at={(ticklabel* cs:1)},anchor=east},ylabel=\small{$y$},
    axis line style={->}
]
\newcommand{\z}{-.55}
\addplot[black,mark=none,samples=100,domain=-2.5:2.5] {e^(x-\z)*((x-\z)^2-2*(x-\z)+2)-e*(x-\z)-2};
\end{axis}
\end{tikzpicture}
\end{center}
\end{minipage}
\solk[25]{
Graph 2 ist richtig. Die Gegenargumente sind:
\begin{itemize}
\item Graph 1: In $[0;1]$ ist $g(x)<0$ aber Graph 1 steigt in diesem Intervall.\c
\item Graph 3: Nach b) ist $I_0(1)=-2$ und nicht $-3,5$.\c
\item Graph 4 hat keine Nullstelle bei $x=0$.\c
\end{itemize}
}
\end{enumerate}

\vfill
\gpkte

\begin{minipage}{0.6\textwidth}

\textit{Angabe der Bewertungseinheiten ohne Gewähr!}
\end{minipage}
\begin{minipage}{0.3\textwidth}
\flushright
\end{minipage}
\begin{minipage}{0.2\textwidth}
\flushleft
%\includegraphics[scale=0.02]{Klee.png}
\includegraphics[scale=0.04]{maxl.png}
\end{minipage}

%\kariert{50}
\end{document}`