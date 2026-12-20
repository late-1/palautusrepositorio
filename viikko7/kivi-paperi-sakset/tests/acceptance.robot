*** Settings ***
Library         Process
Library         RequestsLibrary
Suite Setup     Start Web Server
Suite Teardown  Stop Web Server


*** Variables ***
${BASE_URL}     http://127.0.0.1:5001


*** Keywords ***
Start Web Server
    Start Process    uv    run    python    src/web_app.py
    ...    env:FLASK_DEBUG=0
    Create Session    web_app    ${BASE_URL}
    Wait Until Keyword Succeeds    20x    250ms    Server Is Ready

Stop Web Server
    Terminate All Processes
    Delete All Sessions

Server Is Ready
    ${response}=    GET On Session    web_app    /
    Status Should Be    200

Select Game Mode
    [Arguments]    ${mode}
    ${data}=    Create Dictionary    mode=${mode}
    ${response}=    POST On Session    web_app    /new    data=${data}
    Status Should Be    200
    RETURN    ${response}

Play First Player Win
    ${move}=    Create Dictionary
    ...    ensimmaisen_siirto=k
    ...    tokan_siirto=s
    ${response}=    POST On Session    web_app    /round    data=${move}
    Status Should Be    200
    RETURN    ${response}

Play Second Player Win
    ${move}=    Create Dictionary
    ...    ensimmaisen_siirto=k
    ...    tokan_siirto=p
    ${response}=    POST On Session    web_app    /round    data=${move}
    Status Should Be    200
    RETURN    ${response}

Play Tie
    ${move}=    Create Dictionary
    ...    ensimmaisen_siirto=k
    ...    tokan_siirto=k
    ${response}=    POST On Session    web_app    /round    data=${move}
    Status Should Be    200
    RETURN    ${response}


*** Test Cases ***
Game Starts With Initial Score And Move Selection
    ${response}=    GET On Session    web_app    /
    Status Should Be    200
    Should Contain    ${response.text}    <h1>Kivi-paperi-sakset</h1>
    Should Contain    ${response.text}    <option value="pvp"
    Should Contain    ${response.text}    Ensimmäinen pelaaja: 0
    Should Contain    ${response.text}    Toinen pelaaja / tekoaly: 0
    Should Contain    ${response.text}    Tasapelit: 0

Player Versus Player Mode Can Be Selected
    Select Game Mode    pvp
    ${response}=    GET On Session    web_app    /
    Should Contain    ${response.text}    <legend>Ensimmäinen pelaaja</legend>
    Should Contain    ${response.text}    <legend>Toinen pelaaja</legend>
    Should Contain    ${response.text}    <option value="pvp" selected

Easy AI Mode Can Be Selected And Plays A Move
    Select Game Mode    easy
    ${response}=    GET On Session    web_app    /
    Should Contain    ${response.text}    <option value="easy" selected
    Should Contain    ${response.text}    Valitse siirtosi

    ${move}=    Create Dictionary    ensimmaisen_siirto=k
    ${response}=    POST On Session    web_app    /round    data=${move}
    Status Should Be    200
    Should Contain    ${response.text}    <h2>Edellinen kierros</h2>
    Should Contain    ${response.text}    Ensimmäinen pelaaja: k
    Should Contain    ${response.text}    Toinen pelaaja: p

Improved AI Mode Can Be Selected
    Select Game Mode    improved
    ${response}=    GET On Session    web_app    /
    Should Contain    ${response.text}    <option value="improved" selected
    Should Contain    ${response.text}    Valitse siirtosi

    ${move}=    Create Dictionary    ensimmaisen_siirto=k
    ${response}=    POST On Session    web_app    /round    data=${move}
    Status Should Be    200
    Should Contain    ${response.text}    Toinen pelaaja: k

Player Moves Update Current Score
    Select Game Mode    pvp
    ${move}=    Create Dictionary
    ...    ensimmaisen_siirto=k
    ...    tokan_siirto=k
    ${response}=    POST On Session    web_app    /round    data=${move}
    Status Should Be    200
    Should Contain    ${response.text}    Tasapelit: 1
    Should Contain    ${response.text}    Ensimmäinen pelaaja: k
    Should Contain    ${response.text}    Toinen pelaaja: k

Game With 3-2 Score Continues
    Select Game Mode    pvp
    Play First Player Win
    Play Second Player Win
    Play First Player Win
    Play Second Player Win
    Play First Player Win

    ${response}=    GET On Session    web_app    /
    Should Contain    ${response.text}    Ensimmäinen pelaaja: 3
    Should Contain    ${response.text}    Toinen pelaaja / tekoaly: 2
    Should Not Contain    ${response.text}    <h2>Peli päättyi</h2>
    Should Contain    ${response.text}    <button type="submit">Pelaa kierros</button>

    Play Tie
    ${response}=    GET On Session    web_app    /
    Should Contain    ${response.text}    Tasapelit: 1
    Should Not Contain    ${response.text}    <h2>Peli päättyi</h2>

Game Ends At 3-0 And Blocks More Moves
    Select Game Mode    pvp
    Repeat Keyword    3 times    Play First Player Win

    ${response}=    GET On Session    web_app    /
    Should Contain    ${response.text}    <h2>Peli päättyi</h2>
    Should Contain    ${response.text}    Voittaja: Ensimmäinen pelaaja
    Should Contain    ${response.text}    Ensimmäinen pelaaja: 3
    Should Contain    ${response.text}    Toinen pelaaja / tekoaly: 0
    Should Not Contain    ${response.text}    <button type="submit">Pelaa kierros</button>

    Play Tie
    ${response}=    GET On Session    web_app    /
    Status Should Be    200
    Should Contain    ${response.text}    Ensimmäinen pelaaja: 3
    Should Contain    ${response.text}    Toinen pelaaja / tekoaly: 0
    Should Contain    ${response.text}    Tasapelit: 0

Game Ends At 3-1 And Shows Winner
    Select Game Mode    pvp
    Play First Player Win
    Play First Player Win
    Play Second Player Win
    Play First Player Win

    ${response}=    GET On Session    web_app    /
    Should Contain    ${response.text}    <h2>Peli päättyi</h2>
    Should Contain    ${response.text}    Voittaja: Ensimmäinen pelaaja
    Should Contain    ${response.text}    Ensimmäinen pelaaja: 3
    Should Contain    ${response.text}    Toinen pelaaja / tekoaly: 1
    Should Not Contain    ${response.text}    <button type="submit">Pelaa kierros</button>

Game Ends At 4-2 After Overtime
    Select Game Mode    pvp
    Play First Player Win
    Play Second Player Win
    Play First Player Win
    Play Second Player Win
    Play First Player Win
    Play First Player Win

    ${response}=    GET On Session    web_app    /
    Should Contain    ${response.text}    <h2>Peli päättyi</h2>
    Should Contain    ${response.text}    Voittaja: Ensimmäinen pelaaja
    Should Contain    ${response.text}    Ensimmäinen pelaaja: 4
    Should Contain    ${response.text}    Toinen pelaaja / tekoaly: 2
    Should Not Contain    ${response.text}    <button type="submit">Pelaa kierros</button>

Round History Updates And Resets For A New Game
    Select Game Mode    pvp
    Play Tie
    Play First Player Win

    ${response}=    GET On Session    web_app    /
    Should Contain    ${response.text}    <h2>Kierroshistoria</h2>
    Should Contain    ${response.text}    <td>2</td>
    Should Contain    ${response.text}    <td>1</td>
    Should Contain    ${response.text}    <td>Ensimmäinen pelaaja</td>
    Should Contain    ${response.text}    <td>Tasapeli</td>

    Select Game Mode    pvp
    ${response}=    GET On Session    web_app    /
    Should Contain    ${response.text}    Ei pelattuja kierroksia.
