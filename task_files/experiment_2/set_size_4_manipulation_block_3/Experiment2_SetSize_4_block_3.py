   #!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
This experiment was created using PsychoPy3 Experiment Builder (v2023.2.1),
    on October 15, 2023, at 13:47
If you publish work using this script the most relevant publication is:

    Peirce J, Gray JR, Simpson S, MacAskill M, Höchenberger R, Sogo H, Kastman E, Lindeløv JK. (2019) 
        PsychoPy2: Experiments in behavior made easy Behav Res 51: 195. 
        https://doi.org/10.3758/s13428-018-01193-y

"""

# --- Import packages ---
from psychopy import locale_setup
from psychopy import prefs
from psychopy import plugins
plugins.activatePlugins()
from psychopy import sound, gui, visual, core, data, event, logging, clock, colors, layout
from psychopy.tools import environmenttools
from psychopy.constants import (NOT_STARTED, STARTED, PLAYING, PAUSED,
                                STOPPED, FINISHED, PRESSED, RELEASED, FOREVER, priority)

import numpy as np  # whole numpy lib is available, prepend 'np.'
from numpy import (sin, cos, tan, log, log10, pi, average,
                   sqrt, std, deg2rad, rad2deg, linspace, asarray)
from numpy.random import random, randint, normal, shuffle, choice as randchoice
import os  # handy system and path functions
import sys  # to get file system encoding

import psychopy.iohub as io
from psychopy.hardware import keyboard

# --- Setup global variables (available in all functions) ---
# Ensure that relative paths start from the same directory as this script
_thisDir = os.path.dirname(os.path.abspath(__file__))
# Store info about the experiment session
psychopyVersion = '2023.2.3'
expName = 'manipulation'  # from the Builder filename that created this script
expInfo = {
    'participant': f"{randint(0, 999999):06.0f}",
    'session': '001',
    'date': data.getDateStr(),  # add a simple timestamp
    'expName': expName,
    'psychopyVersion': psychopyVersion,
}


def showExpInfoDlg(expInfo):
    """
    Show participant info dialog.
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    
    Returns
    ==========
    dict
        Information about this experiment.
    """
    # temporarily remove keys which the dialog doesn't need to show
    poppedKeys = {
        'date': expInfo.pop('date', data.getDateStr()),
        'expName': expInfo.pop('expName', expName),
        'psychopyVersion': expInfo.pop('psychopyVersion', psychopyVersion),
    }
    # show participant info dialog
    dlg = gui.DlgFromDict(dictionary=expInfo, sortKeys=False, title=expName)
    if dlg.OK == False:
        core.quit()  # user pressed cancel
    # restore hidden keys
    expInfo.update(poppedKeys)
    # return expInfo
    return expInfo


def setupData(expInfo, dataDir=None):
    """
    Make an ExperimentHandler to handle trials and saving.
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    dataDir : Path, str or None
        Folder to save the data to, leave as None to create a folder in the current directory.    
    Returns
    ==========
    psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    """
    
    # data file name stem = absolute path + name; later add .psyexp, .csv, .log, etc
    if dataDir is None:
        dataDir = _thisDir
    filename = u'data/%s_%s' % (expInfo['participant'], expName)
    # make sure filename is relative to dataDir
    if os.path.isabs(filename):
        dataDir = os.path.commonprefix([dataDir, filename])
        filename = os.path.relpath(filename, dataDir)
    
    # an ExperimentHandler isn't essential but helps with data saving
    thisExp = data.ExperimentHandler(
        name=expName, version='',
        extraInfo=expInfo, runtimeInfo=None,
        originPath="/Users/vicslaptop/Library/CloudStorage/Box-Box/study1_manipulation_external/load4_3/4_3.py",
        savePickle=True, saveWideText=True,
        dataFileName=dataDir + os.sep + filename, sortColumns='time'
    )
    thisExp.setPriority('thisRow.t', priority.CRITICAL)
    thisExp.setPriority('expName', priority.LOW)
    # return experiment handler
    return thisExp


def setupLogging(filename):
    """
    Setup a log file and tell it what level to log at.
    
    Parameters
    ==========
    filename : str or pathlib.Path
        Filename to save log file and data files as, doesn't need an extension.
    
    Returns
    ==========
    psychopy.logging.LogFile
        Text stream to receive inputs from the logging system.
    """
    # save a log file for detail verbose info
    logFile = logging.LogFile(filename+'.log', level=logging.EXP)
    logging.console.setLevel(logging.WARNING)  # this outputs to the screen, not a file
    # return log file
    return logFile


def setupWindow(expInfo=None, win=None):
    """
    Setup the Window
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    win : psychopy.visual.Window
        Window to setup - leave as None to create a new window.
    
    Returns
    ==========
    psychopy.visual.Window
        Window in which to run this experiment.
    """
    if win is None:
        # if not given a window to setup, make one
        win = visual.Window(
            size=(1024, 768), fullscr=True, screen=0,
            winType='pyglet', allowStencil=False,
            monitor='testMonitor', color=[0,0,0], colorSpace='rgb',
            backgroundImage='', backgroundFit='none',
            blendMode='avg', useFBO=True,
            units='height'
        )
        if expInfo is not None:
            # store frame rate of monitor if we can measure it
            expInfo['frameRate'] = win.getActualFrameRate()
    else:
        # if we have a window, just set the attributes which are safe to set
        win.color = [0,0,0]
        win.colorSpace = 'rgb'
        win.backgroundImage = ''
        win.backgroundFit = 'none'
        win.units = 'height'
    win.mouseVisible = False
    win.hideMessage()
    return win


def setupInputs(expInfo, thisExp, win):
    """
    Setup whatever inputs are available (mouse, keyboard, eyetracker, etc.)
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window in which to run this experiment.
    Returns
    ==========
    dict
        Dictionary of input devices by name.
    """
    # --- Setup input devices ---
    inputs = {}
    ioConfig = {}
    
    # Setup iohub keyboard
    ioConfig['Keyboard'] = dict(use_keymap='psychopy')
    
    ioSession = '1'
    if 'session' in expInfo:
        ioSession = str(expInfo['session'])
    ioServer = io.launchHubServer(window=win, **ioConfig)
    eyetracker = None
    
    # create a default keyboard (e.g. to check for escape)
    defaultKeyboard = keyboard.Keyboard(backend='iohub')
    # return inputs dict
    return {
        'ioServer': ioServer,
        'defaultKeyboard': defaultKeyboard,
        'eyetracker': eyetracker,
    }

def pauseExperiment(thisExp, inputs=None, win=None, timers=[], playbackComponents=[]):
    """
    Pause this experiment, preventing the flow from advancing to the next routine until resumed.
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    inputs : dict
        Dictionary of input devices by name.
    win : psychopy.visual.Window
        Window for this experiment.
    timers : list, tuple
        List of timers to reset once pausing is finished.
    playbackComponents : list, tuple
        List of any components with a `pause` method which need to be paused.
    """
    # if we are not paused, do nothing
    if thisExp.status != PAUSED:
        return
    
    # pause any playback components
    for comp in playbackComponents:
        comp.pause()
    # prevent components from auto-drawing
    win.stashAutoDraw()
    # run a while loop while we wait to unpause
    while thisExp.status == PAUSED:
        # make sure we have a keyboard
        if inputs is None:
            inputs = {
                'defaultKeyboard': keyboard.Keyboard(backend='ioHub')
            }
        # check for quit (typically the Esc key)
        if inputs['defaultKeyboard'].getKeys(keyList=['escape']):
            endExperiment(thisExp, win=win, inputs=inputs)
        # flip the screen
        win.flip()
    # if stop was requested while paused, quit
    if thisExp.status == FINISHED:
        endExperiment(thisExp, inputs=inputs, win=win)
    # resume any playback components
    for comp in playbackComponents:
        comp.play()
    # restore auto-drawn components
    win.retrieveAutoDraw()
    # reset any timers
    for timer in timers:
        timer.reset()


def run(expInfo, thisExp, win, inputs, globalClock=None, thisSession=None):
    """
    Run the experiment flow.
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    psychopy.visual.Window
        Window in which to run this experiment.
    inputs : dict
        Dictionary of input devices by name.
    globalClock : psychopy.core.clock.Clock or None
        Clock to get global time from - supply None to make a new one.
    thisSession : psychopy.session.Session or None
        Handle of the Session object this experiment is being run from, if any.
    """
    # mark experiment as started
    thisExp.status = STARTED
    # make sure variables created by exec are available globally
    exec = environmenttools.setExecEnvironment(globals())
    # get device handles from dict of input devices
    ioServer = inputs['ioServer']
    defaultKeyboard = inputs['defaultKeyboard']
    eyetracker = inputs['eyetracker']
    # make sure we're running in the directory for this experiment
    os.chdir(_thisDir)
    # get filename from ExperimentHandler for convenience
    filename = thisExp.dataFileName
    frameTolerance = 0.001  # how close to onset before 'same' frame
    endExpNow = False  # flag for 'escape' or other condition => quit the exp
    # get frame duration from frame rate in expInfo
    if 'frameRate' in expInfo and expInfo['frameRate'] is not None:
        frameDur = 1.0 / round(expInfo['frameRate'])
    else:
        frameDur = 1.0 / 60.0  # could not measure, so guess
    
    # Start Code - component code to be run after the window creation
    
    # --- Initialize components for Routine "Instructions" ---
    WelcomeScreen = visual.TextStim(win=win, name='WelcomeScreen',
        text='\n\nWelcome!\nIn this task, you will see blue squares appearing in a grid.\nRemember  the location of these squares.\nThese squares will only appear for a very short time! \nRemember to flip the squares if you see a thick black line. \n\npress space to begin\n\n\n\n\n\n',
        font='Open Sans',
        units='height', pos=(0, 0), height=0.03, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    SpaceToBegin = keyboard.Keyboard()
    
    # --- Initialize components for Routine "manipulation" ---
    mouse = event.Mouse(win=win)
    x, y = [None, None]
    mouse.mouseClock = core.Clock()
    A1 = visual.Rect(
        win=win, name='A1',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.1875, 0.2625), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-1.0, interpolate=True)
    A2 = visual.Rect(
        win=win, name='A2',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.1875, 0.1875), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-2.0, interpolate=True)
    A3 = visual.Rect(
        win=win, name='A3',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.1875, 0.1125), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-3.0, interpolate=True)
    A4 = visual.Rect(
        win=win, name='A4',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.1875, 0.0375), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-4.0, interpolate=True)
    A5 = visual.Rect(
        win=win, name='A5',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.1875, -0.0375), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-5.0, interpolate=True)
    A6 = visual.Rect(
        win=win, name='A6',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.1875, -0.1125), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-6.0, interpolate=True)
    A7 = visual.Rect(
        win=win, name='A7',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.1875, -0.1875), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-7.0, interpolate=True)
    A8 = visual.Rect(
        win=win, name='A8',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.1875, -0.2625), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-8.0, interpolate=True)
    B1 = visual.Rect(
        win=win, name='B1',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.1125, 0.2625), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-9.0, interpolate=True)
    B2 = visual.Rect(
        win=win, name='B2',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.1125, 0.1875), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-10.0, interpolate=True)
    B3 = visual.Rect(
        win=win, name='B3',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.1125, 0.1125), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-11.0, interpolate=True)
    B4 = visual.Rect(
        win=win, name='B4',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.1125, 0.0375), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-12.0, interpolate=True)
    B5 = visual.Rect(
        win=win, name='B5',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.1125, -0.0375), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-13.0, interpolate=True)
    B6 = visual.Rect(
        win=win, name='B6',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.1125, -0.1125), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-14.0, interpolate=True)
    B7 = visual.Rect(
        win=win, name='B7',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.1125, -0.1875), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-15.0, interpolate=True)
    B8 = visual.Rect(
        win=win, name='B8',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.1125, -0.2625), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-16.0, interpolate=True)
    C1 = visual.Rect(
        win=win, name='C1',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.0375, 0.2625), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-17.0, interpolate=True)
    C2 = visual.Rect(
        win=win, name='C2',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.0375, 0.1875), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-18.0, interpolate=True)
    C3 = visual.Rect(
        win=win, name='C3',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.0375, 0.1125), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-19.0, interpolate=True)
    C4 = visual.Rect(
        win=win, name='C4',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.0375, 0.0375), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-20.0, interpolate=True)
    C5 = visual.Rect(
        win=win, name='C5',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.0375, -0.0375), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-21.0, interpolate=True)
    C6 = visual.Rect(
        win=win, name='C6',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.0375, -0.1125), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-22.0, interpolate=True)
    C7 = visual.Rect(
        win=win, name='C7',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.0375, -0.1875), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-23.0, interpolate=True)
    C8 = visual.Rect(
        win=win, name='C8',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.0375, -0.2625), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-24.0, interpolate=True)
    D1 = visual.Rect(
        win=win, name='D1',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.0375, 0.2625), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-25.0, interpolate=True)
    D2 = visual.Rect(
        win=win, name='D2',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.0375, 0.1875), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-26.0, interpolate=True)
    D3 = visual.Rect(
        win=win, name='D3',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.0375, 0.1125), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-27.0, interpolate=True)
    D4 = visual.Rect(
        win=win, name='D4',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.0375, 0.0375), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-28.0, interpolate=True)
    D5 = visual.Rect(
        win=win, name='D5',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.0375, -0.0375), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-29.0, interpolate=True)
    D6 = visual.Rect(
        win=win, name='D6',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.0375, -0.1125), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-30.0, interpolate=True)
    D7 = visual.Rect(
        win=win, name='D7',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.0375, -0.1875), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-31.0, interpolate=True)
    D8 = visual.Rect(
        win=win, name='D8',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.0375, -0.2625), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-32.0, interpolate=True)
    E1 = visual.Rect(
        win=win, name='E1',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.1125, 0.2625), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-33.0, interpolate=True)
    E2 = visual.Rect(
        win=win, name='E2',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.1125, 0.1875), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-34.0, interpolate=True)
    E3 = visual.Rect(
        win=win, name='E3',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.1125, 0.1125), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-35.0, interpolate=True)
    E4 = visual.Rect(
        win=win, name='E4',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.1125, 0.0375), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-36.0, interpolate=True)
    E5 = visual.Rect(
        win=win, name='E5',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.1125, -0.0375), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-37.0, interpolate=True)
    E6 = visual.Rect(
        win=win, name='E6',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.1125, -0.1125), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-38.0, interpolate=True)
    E7 = visual.Rect(
        win=win, name='E7',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.1125, -0.1875), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-39.0, interpolate=True)
    E8 = visual.Rect(
        win=win, name='E8',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.1125, -0.2625), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-40.0, interpolate=True)
    F1 = visual.Rect(
        win=win, name='F1',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.1875, 0.2625), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-41.0, interpolate=True)
    F2 = visual.Rect(
        win=win, name='F2',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.1875, 0.1875), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-42.0, interpolate=True)
    F3 = visual.Rect(
        win=win, name='F3',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.1875, 0.1125), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-43.0, interpolate=True)
    F4 = visual.Rect(
        win=win, name='F4',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.1875, 0.0375), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-44.0, interpolate=True)
    F5 = visual.Rect(
        win=win, name='F5',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.1875, -0.0375), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-45.0, interpolate=True)
    F6 = visual.Rect(
        win=win, name='F6',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.1875, -0.1125), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-46.0, interpolate=True)
    F7 = visual.Rect(
        win=win, name='F7',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.1875, -0.1875), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-47.0, interpolate=True)
    F8 = visual.Rect(
        win=win, name='F8',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.1875, -0.2625), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor=[0.5608, 0.5608, 0.5608],
        opacity=None, depth=-48.0, interpolate=True)
    S1 = visual.Rect(
        win=win, name='S1',units='height', 
        width=(0.075,0.075)[0], height=(0.075,0.075)[1],
        ori=0.0, pos=[0,0], anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='blue',
        opacity=None, depth=-49.0, interpolate=True)
    S2 = visual.Rect(
        win=win, name='S2',units='height', 
        width=(0.075,0.075)[0], height=(0.075,0.075)[1],
        ori=0.0, pos=[0,0], anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='blue',
        opacity=None, depth=-50.0, interpolate=True)
    S3 = visual.Rect(
        win=win, name='S3',units='height', 
        width=(0.075,0.075)[0], height=(0.075,0.075)[1],
        ori=0.0, pos=[0,0], anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='blue',
        opacity=None, depth=-49.0, interpolate=True)
    S4 = visual.Rect(
        win=win, name='S4',units='height', 
        width=(0.075,0.075)[0], height=(0.075,0.075)[1],
        ori=0.0, pos=[0,0], anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='blue',
        opacity=None, depth=-50.0, interpolate=True)
    
    A1_Mask = visual.ImageStim(
        win=win,
        name='A1_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.1875,0.2625), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-51.0)
    A2_Mask = visual.ImageStim(
        win=win,
        name='A2_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.1875,0.1875), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-52.0)
    A3_Mask = visual.ImageStim(
        win=win,
        name='A3_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.1875,0.1125), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-53.0)
    A4_Mask = visual.ImageStim(
        win=win,
        name='A4_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.1875,0.0375), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-54.0)
    A5_Mask = visual.ImageStim(
        win=win,
        name='A5_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.1875,-0.0375), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-55.0)
    A6_Mask = visual.ImageStim(
        win=win,
        name='A6_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.1875,-0.1125), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-56.0)
    A7_Mask = visual.ImageStim(
        win=win,
        name='A7_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.1875,-0.1875), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-57.0)
    A8_Mask = visual.ImageStim(
        win=win,
        name='A8_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.1875,-0.2625), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-58.0)
    B1_Mask = visual.ImageStim(
        win=win,
        name='B1_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.1125,0.2625), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-59.0)
    B2_Mask = visual.ImageStim(
        win=win,
        name='B2_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.1125,0.1875), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-60.0)
    B3_Mask = visual.ImageStim(
        win=win,
        name='B3_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.1125,0.1125), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-61.0)
    B4_Mask = visual.ImageStim(
        win=win,
        name='B4_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.1125,0.0375), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-62.0)
    B5_Mask = visual.ImageStim(
        win=win,
        name='B5_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.1125,-0.0375), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-63.0)
    B6_Mask = visual.ImageStim(
        win=win,
        name='B6_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.1125,-0.1125), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-64.0)
    B7_Mask = visual.ImageStim(
        win=win,
        name='B7_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.1125,-0.1875), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-65.0)
    B8_Mask = visual.ImageStim(
        win=win,
        name='B8_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.1125,-0.2625), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-66.0)
    C1_Mask = visual.ImageStim(
        win=win,
        name='C1_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.0375,0.2625), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-67.0)
    C2_Mask = visual.ImageStim(
        win=win,
        name='C2_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.0375,0.1875), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-68.0)
    C3_Mask = visual.ImageStim(
        win=win,
        name='C3_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.0375,0.1125), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-69.0)
    C4_Mask = visual.ImageStim(
        win=win,
        name='C4_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.0375,0.0375), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-70.0)
    C5_Mask = visual.ImageStim(
        win=win,
        name='C5_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.0375,-0.0375), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-71.0)
    C6_Mask = visual.ImageStim(
        win=win,
        name='C6_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.0375,-0.1125), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-72.0)
    C7_Mask = visual.ImageStim(
        win=win,
        name='C7_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.0375,-0.1875), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-73.0)
    C8_Mask = visual.ImageStim(
        win=win,
        name='C8_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.0375,-0.2625), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-74.0)
    D1_Mask = visual.ImageStim(
        win=win,
        name='D1_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(0.0375,0.2625), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-75.0)
    D2_Mask = visual.ImageStim(
        win=win,
        name='D2_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(0.0375,0.1875), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-76.0)
    D3_Mask = visual.ImageStim(
        win=win,
        name='D3_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(0.0375,0.1125), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-77.0)
    D4_Mask = visual.ImageStim(
        win=win,
        name='D4_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(0.0375,0.0375), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-78.0)
    D5_Mask = visual.ImageStim(
        win=win,
        name='D5_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(0.0375,-0.0375), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-79.0)
    D6_Mask = visual.ImageStim(
        win=win,
        name='D6_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(0.0375,-0.1125), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-80.0)
    D7_Mask = visual.ImageStim(
        win=win,
        name='D7_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(0.0375,-0.1875), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-81.0)
    D8_Mask = visual.ImageStim(
        win=win,
        name='D8_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(0.0375,-0.2625), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-82.0)
    E1_Mask = visual.ImageStim(
        win=win,
        name='E1_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(0.1125,0.2625), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-83.0)
    E2_Mask = visual.ImageStim(
        win=win,
        name='E2_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(0.1125,0.1875), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-84.0)
    E3_Mask = visual.ImageStim(
        win=win,
        name='E3_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(0.1125,0.1125), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-85.0)
    E4_Mask = visual.ImageStim(
        win=win,
        name='E4_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(0.1125,0.0375), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-86.0)
    E5_Mask = visual.ImageStim(
        win=win,
        name='E5_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(0.1125,-0.0375), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-87.0)
    E6_Mask = visual.ImageStim(
        win=win,
        name='E6_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(0.1125,-0.1125), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-88.0)
    E7_Mask = visual.ImageStim(
        win=win,
        name='E7_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(0.1125,-0.1875), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-89.0)
    E8_Mask = visual.ImageStim(
        win=win,
        name='E8_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(0.1125,-0.2625), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-90.0)
    F1_Mask = visual.ImageStim(
        win=win,
        name='F1_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(0.1875,0.2625), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-91.0)
    F2_Mask = visual.ImageStim(
        win=win,
        name='F2_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(0.1875,0.1875), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-92.0)
    F3_Mask = visual.ImageStim(
        win=win,
        name='F3_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(0.1875,0.1125), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-93.0)
    F4_Mask = visual.ImageStim(
        win=win,
        name='F4_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(0.1875,0.0375), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-94.0)
    F5_Mask = visual.ImageStim(
        win=win,
        name='F5_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(0.1875,-0.0375), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-95.0)
    F6_Mask = visual.ImageStim(
        win=win,
        name='F6_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(0.1875,-0.1125), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-96.0)
    F7_Mask = visual.ImageStim(
        win=win,
        name='F7_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(0.1875,-0.1875), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-97.0)
    F8_Mask = visual.ImageStim(
        win=win,
        name='F8_Mask', units='height', 
        image='VWM_Mask.png', mask=None, anchor='center',
        ori=0.0, pos=(0.1875,-0.2625), size=(0.075,0.075),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-98.0)
        
    grey_square = visual.Rect(
        win=win, name='grey_square',units='height', 
        width=(0.45, 0.3)[0], height=(0.45, 0.3)[1],
        ori=0.0, pos=[0,0], anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='grey', fillColor='grey',
        opacity=None, depth=-160.0, interpolate=True)
         
    A1_red = visual.Rect(
        win=win, name='A1_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.1875, 0.2625), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-99.0, interpolate=True)
    A2_red = visual.Rect(
        win=win, name='A2_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.1875, 0.1875), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-100.0, interpolate=True)
    A3_red = visual.Rect(
        win=win, name='A3_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.1875, 0.1125), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-101.0, interpolate=True)
    A4_red = visual.Rect(
        win=win, name='A4_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.1875, 0.0375), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-102.0, interpolate=True)
    A5_red = visual.Rect(
        win=win, name='A5_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.1875, -0.0375), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-103.0, interpolate=True)
    A6_red = visual.Rect(
        win=win, name='A6_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.1875, -0.1125), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-104.0, interpolate=True)
    A7_red = visual.Rect(
        win=win, name='A7_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.1875, -0.1875), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-105.0, interpolate=True)
    A8_red = visual.Rect(
        win=win, name='A8_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.1875, -0.2625), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-106.0, interpolate=True)
    B1_red = visual.Rect(
        win=win, name='B1_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.1125, 0.2625), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-107.0, interpolate=True)
    B2_red = visual.Rect(
        win=win, name='B2_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.1125, 0.1875), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-108.0, interpolate=True)
    B3_red = visual.Rect(
        win=win, name='B3_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.1125, 0.1125), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-109.0, interpolate=True)
    B4_red = visual.Rect(
        win=win, name='B4_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.1125, 0.0375), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-110.0, interpolate=True)
    B5_red = visual.Rect(
        win=win, name='B5_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.1125, -0.0375), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-111.0, interpolate=True)
    B6_red = visual.Rect(
        win=win, name='B6_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.1125, -0.1125), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-112.0, interpolate=True)
    B7_red = visual.Rect(
        win=win, name='B7_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.1125, -0.1875), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-113.0, interpolate=True)
    B8_red = visual.Rect(
        win=win, name='B8_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.1125, -0.2625), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-114.0, interpolate=True)
    C1_red = visual.Rect(
        win=win, name='C1_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.0375, 0.2625), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-115.0, interpolate=True)
    C2_red = visual.Rect(
        win=win, name='C2_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.0375, 0.1875), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-116.0, interpolate=True)
    C3_red = visual.Rect(
        win=win, name='C3_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.0375, 0.1125), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-117.0, interpolate=True)
    C4_red = visual.Rect(
        win=win, name='C4_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.0375, 0.0375), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-118.0, interpolate=True)
    C5_red = visual.Rect(
        win=win, name='C5_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.0375, -0.0375), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-119.0, interpolate=True)
    C6_red = visual.Rect(
        win=win, name='C6_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.0375, -0.1125), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-120.0, interpolate=True)
    C7_red = visual.Rect(
        win=win, name='C7_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.0375, -0.1875), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-121.0, interpolate=True)
    C8_red = visual.Rect(
        win=win, name='C8_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(-0.0375, -0.2625), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-122.0, interpolate=True)
    D1_red = visual.Rect(
        win=win, name='D1_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.0375, 0.2625), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-123.0, interpolate=True)
    D2_red = visual.Rect(
        win=win, name='D2_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.0375, 0.1875), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-124.0, interpolate=True)
    D3_red = visual.Rect(
        win=win, name='D3_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.0375, 0.1125), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-125.0, interpolate=True)
    D4_red = visual.Rect(
        win=win, name='D4_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.0375, 0.0375), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-126.0, interpolate=True)
    D5_red = visual.Rect(
        win=win, name='D5_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.0375, -0.0375), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-127.0, interpolate=True)
    D6_red = visual.Rect(
        win=win, name='D6_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.0375, -0.1125), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-128.0, interpolate=True)
    D7_red = visual.Rect(
        win=win, name='D7_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.0375, -0.1875), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-129.0, interpolate=True)
    D8_red = visual.Rect(
        win=win, name='D8_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.0375, -0.2625), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-130.0, interpolate=True)
    E1_red = visual.Rect(
        win=win, name='E1_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.1125, 0.2625), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-131.0, interpolate=True)
    E2_red = visual.Rect(
        win=win, name='E2_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.1125, 0.1875), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-132.0, interpolate=True)
    E3_red = visual.Rect(
        win=win, name='E3_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.1125, 0.1125), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-133.0, interpolate=True)
    E4_red = visual.Rect(
        win=win, name='E4_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.1125, 0.0375), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-134.0, interpolate=True)
    E5_red = visual.Rect(
        win=win, name='E5_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.1125, -0.0375), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-135.0, interpolate=True)
    E6_red = visual.Rect(
        win=win, name='E6_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.1125, -0.1125), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-136.0, interpolate=True)
    E7_red = visual.Rect(
        win=win, name='E7_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.1125, -0.1875), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-137.0, interpolate=True)
    E8_red = visual.Rect(
        win=win, name='E8_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.1125, -0.2625), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-138.0, interpolate=True)
    F1_red = visual.Rect(
        win=win, name='F1_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.1875, 0.2625), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-139.0, interpolate=True)
    F2_red = visual.Rect(
        win=win, name='F2_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.1875, 0.1875), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-140.0, interpolate=True)
    F3_red = visual.Rect(
        win=win, name='F3_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.1875, 0.1125), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-141.0, interpolate=True)
    F4_red = visual.Rect(
        win=win, name='F4_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.1875, 0.0375), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-142.0, interpolate=True)
    F5_red = visual.Rect(
        win=win, name='F5_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.1875, -0.0375), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-143.0, interpolate=True)
    F6_red = visual.Rect(
        win=win, name='F6_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.1875, -0.1125), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-144.0, interpolate=True)
    F7_red = visual.Rect(
        win=win, name='F7_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1],
        ori=0.0, pos=(0.1875, -0.1875), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-145.0, interpolate=True)
    F8_red = visual.Rect(
        win=win, name='F8_red',units='height', 
        width=(0.075, 0.075)[0], height=(0.075, 0.075)[1], 
        ori=0.0, pos=(0.1875, -0.2625), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='red',
        opacity=None, depth=-146.0, interpolate=True)
    
    horizontal_line = visual.Rect(
        win=win, name='horizontal_line',units='height', 
        width=(0.45, 0.005)[0], height=(0.45, 0.005)[1],
        ori=0.0, pos=(0, 0), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='black',
        opacity=None, depth=-150.0, interpolate=True)
            
    # Run 'Begin Experiment' code from code_4
    square_names = ['A1', 'A2', 'A3', 'A4', 'A5', 'A6', 'A7', 'A8',
                    'B1', 'B2', 'B3', 'B4', 'B5', 'B6', 'B7', 'B8',
                    'C1', 'C2', 'C3', 'C4', 'C5', 'C6', 'C7', 'C8',
                    'D1', 'D2', 'D3', 'D4', 'D5', 'D6', 'D7', 'D8',
                    'E1', 'E2', 'E3', 'E4', 'E5', 'E6', 'E7', 'E8',
                    'F1', 'F2', 'F3', 'F4', 'F5', 'F6', 'F7', 'F8']
    clicked_square_names = []
    clicked_squares = []
    num_clicked = 0
    continue_experiment = False
    SpacetoEnterAnswer = keyboard.Keyboard()
    EnterAnswer = visual.TextStim(win=win, name='EnterAnswer',
        text='Press space bar to submit your answers',
        font='Open Sans',
        units='height', pos=(0, -0.4), height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-149.0);
    fixationCross1 = visual.ShapeStim(
        win=win, name='fixationCross1', vertices='cross',units='height', 
        size=(0.02, 0.02),  
        ori=0.0, pos=(0, 0), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='black',
        opacity=None, depth=-151.0, interpolate=True)
    
    hemisphereCue = visual.ShapeStim(
        win=win, name='hemisphereCue', vertices='arrow',units='height', 
        size=(0.02, 0.02),
        ori=1.0, pos=(0, 0), anchor='center',
        lineWidth=1.0,     colorSpace='rgb',  lineColor='black', fillColor='black',
        opacity=None, depth=-153.0, interpolate=True)
    
    # create some handy timers
    if globalClock is None:
        globalClock = core.Clock()  # to track the time since experiment started
    if ioServer is not None:
        ioServer.syncClock(globalClock)
    logging.setDefaultClock(globalClock)
    routineTimer = core.Clock()  # to track time remaining of each (possibly non-slip) routine
    win.flip()  # flip window to reset last flip timer
    # store the exact time the global clock started
    expInfo['expStart'] = data.getDateStr(format='%Y-%m-%d %Hh%M.%S.%f %z', fractionalSecondDigits=6)
    
    # --- Prepare to start Routine "Instructions" ---
    continueRoutine = True
    # update component parameters for each repeat
    thisExp.addData('Instructions.started', globalClock.getTime())
    SpaceToBegin.keys = []
    SpaceToBegin.rt = []
    _SpaceToBegin_allKeys = []
    # keep track of which components have finished
    InstructionsComponents = [WelcomeScreen, SpaceToBegin]
    for thisComponent in InstructionsComponents:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "Instructions" ---
    routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *WelcomeScreen* updates
        
        # if WelcomeScreen is starting this frame...
        if WelcomeScreen.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            WelcomeScreen.frameNStart = frameN  # exact frame index
            WelcomeScreen.tStart = t  # local t and not account for scr refresh
            WelcomeScreen.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(WelcomeScreen, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'WelcomeScreen.started')
            # update status
            WelcomeScreen.status = STARTED
            WelcomeScreen.setAutoDraw(True)
        
        # if WelcomeScreen is active this frame...
        if WelcomeScreen.status == STARTED:
            # update params
            pass
        
        # *SpaceToBegin* updates
        waitOnFlip = False
        
        # if SpaceToBegin is starting this frame...
        if SpaceToBegin.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            SpaceToBegin.frameNStart = frameN  # exact frame index
            SpaceToBegin.tStart = t  # local t and not account for scr refresh
            SpaceToBegin.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(SpaceToBegin, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'SpaceToBegin.started')
            # update status
            SpaceToBegin.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(SpaceToBegin.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(SpaceToBegin.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if SpaceToBegin.status == STARTED and not waitOnFlip:
            theseKeys = SpaceToBegin.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _SpaceToBegin_allKeys.extend(theseKeys)
            if len(_SpaceToBegin_allKeys):
                SpaceToBegin.keys = _SpaceToBegin_allKeys[-1].name  # just the last key pressed
                SpaceToBegin.rt = _SpaceToBegin_allKeys[-1].rt
                SpaceToBegin.duration = _SpaceToBegin_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, inputs=inputs, win=win)
            return
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in InstructionsComponents:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "Instructions" ---
    for thisComponent in InstructionsComponents:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    thisExp.addData('Instructions.stopped', globalClock.getTime())
    # check responses
    if SpaceToBegin.keys in ['', [], None]:  # No response was made
        SpaceToBegin.keys = None
    thisExp.addData('SpaceToBegin.keys',SpaceToBegin.keys)
    if SpaceToBegin.keys != None:  # we had a response
        thisExp.addData('SpaceToBegin.rt', SpaceToBegin.rt)
        thisExp.addData('SpaceToBegin.duration', SpaceToBegin.duration)
    thisExp.nextEntry()
    # the Routine "Instructions" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # set up handler to look after randomisation of conditions etc
    trials = data.TrialHandler(nReps=1.0, method='random', 
        extraInfo=expInfo, originPath=-1,
        trialList=data.importConditions('load4_3.xlsx'),
        seed=None, name='trials')
    thisExp.addLoop(trials)  # add the loop to the experiment
    thisTrial = trials.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisTrial.rgb)
    if thisTrial != None:
        for paramName in thisTrial:
            globals()[paramName] = thisTrial[paramName]
    
    for thisTrial in trials:
        currentLoop = trials
        thisExp.timestampOnFlip(win, 'thisRow.t')
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                inputs=inputs, 
                win=win, 
                timers=[routineTimer], 
                playbackComponents=[]
        )
        # abbreviate parameter names if possible (e.g. rgb = thisTrial.rgb)
        if thisTrial != None:
            for paramName in thisTrial:
                globals()[paramName] = thisTrial[paramName]
        
        # --- Prepare to start Routine "manipulation" ---
        continueRoutine = True
        # update component parameters for each repeat
        thisExp.addData('manipulation.started', globalClock.getTime())
        # setup some python lists for storing info about the mouse
        mouse.x = []
        mouse.y = []
        mouse.leftButton = []
        mouse.midButton = []
        mouse.rightButton = []
        mouse.time = []
        mouse.clicked_name = []
        gotValidClick = False  # until a click is received
        S1.setPos((S1_x, S1_y))
        S2.setPos((S2_x, S2_y))
        S3.setPos((S3_x, S3_y))
        S4.setPos((S4_x, S4_y))
        grey_square.setPos((grey_square_x,grey_square_y))
        # Run 'Begin Routine' code from code_4
        # Begin Routine tab
        # Reset clicked square lists at the beginning of each trial
        clicked_square_names = []
        clicked_squares = []
        num_clicked = 0
        
        SpacetoEnterAnswer.keys = []
        SpacetoEnterAnswer.rt = []
        _SpacetoEnterAnswer_allKeys = []
        hemisphereCue.setOri(cue_position)
        # keep track of which components have finished
        manipulationComponents = [mouse, A1, A2, A3, A4, A5, A6, A7, A8, B1, B2, B3, B4, B5, B6, B7, B8, C1, C2, C3, C4, C5, C6, C7, C8, D1, D2, D3, D4, D5, D6, D7, D8, E1, E2, E3,
        E4, E5, E6, E7, E8, F1, F2, F3, F4, F5, F6, F7, F8, S1, S2, S3, S4, A1_Mask, A2_Mask, A3_Mask, A4_Mask, A5_Mask, A6_Mask, A7_Mask, A8_Mask, B1_Mask, B2_Mask, B3_Mask, B4_Mask, 
        B5_Mask, B6_Mask, B7_Mask, B8_Mask, C1_Mask, C2_Mask, C3_Mask, C4_Mask, C5_Mask, C6_Mask, C7_Mask, C8_Mask, D1_Mask, D2_Mask, D3_Mask, D4_Mask, D5_Mask, D6_Mask, 
        D7_Mask, D8_Mask, E1_Mask, E2_Mask, E3_Mask, E4_Mask, E5_Mask, E6_Mask, E7_Mask, E8_Mask, F1_Mask, F2_Mask, F3_Mask, F4_Mask, F5_Mask, F6_Mask, F7_Mask, F8_Mask, 
        grey_square, A1_red, A2_red, A3_red, A4_red, A5_red, A6_red, A7_red, A8_red, B1_red, B2_red, B3_red, B4_red, B5_red, B6_red, B7_red, B8_red, C1_red, C2_red, C3_red, C4_red, 
        C5_red, C6_red, C7_red, C8_red, D1_red, D2_red, D3_red, D4_red, D5_red, D6_red, D7_red, D8_red, E1_red, E2_red, E3_red, E4_red, E5_red, E6_red, E7_red, E8_red, 
        F1_red, F2_red, F3_red, F4_red, F5_red, F6_red, F7_red, F8_red, horizontal_line, SpacetoEnterAnswer, EnterAnswer, fixationCross1, hemisphereCue]
        
        for thisComponent in manipulationComponents:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "manipulation" ---
        routineForceEnded = not continueRoutine
        while continueRoutine:
            win.mouseVisible = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            # *mouse* updates
            
            # if mouse is starting this frame...
            if mouse.status == NOT_STARTED and tThisFlip >= 4.9-frameTolerance:
                # keep track of start time/frame for later
                mouse.frameNStart = frameN  # exact frame index
                mouse.tStart = t  # local t and not account for scr refresh
                mouse.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(mouse, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'mouse.started')
                # update status
                mouse.status = STARTED
                mouse.mouseClock.reset()
                prevButtonState = mouse.getPressed()  # if button is down already this ISN'T a new click
            if mouse.status == STARTED:  # only update if started and not finished!
                buttons = mouse.getPressed()
                if buttons != prevButtonState:  # button state changed?
                    prevButtonState = buttons
                    if sum(buttons) > 0:  # state changed to a new click
                        # check if the mouse was inside our 'clickable' objects
                        gotValidClick = False
                        clickableList = environmenttools.getFromNames([A1, A2, A3, A4, A5, A6, A7, A8, B1, B2, B3, B4, B5, B6, B7, B8, C1, C2, C3, C4, C5, C6, C7, C8, D1, D2, D3, D4, D5, D6 ,D7, D8, E1, E2, E3, E4, E5, E6, E7, E8, F1, F2, F3, F4, F5, F6, F7, F8], namespace=locals())
                        for obj in clickableList:
                            # is this object clicked on?
                            if obj.contains(mouse):
                                gotValidClick = True
                                mouse.clicked_name.append(obj.name)
                        x, y = mouse.getPos()
                        mouse.x.append(x)
                        mouse.y.append(y)
                        buttons = mouse.getPressed()
                        mouse.leftButton.append(buttons[0])
                        mouse.midButton.append(buttons[1])
                        mouse.rightButton.append(buttons[2])
                        mouse.time.append(mouse.mouseClock.getTime())
        
            # *A1* updates
            
            # if A1 is starting this frame...
            if A1.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                A1.frameNStart = frameN  # exact frame index
                A1.tStart = t  # local t and not account for scr refresh
                A1.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(A1, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'A1.started')
                # update status
                A1.status = STARTED
                A1.setAutoDraw(True)
            
            # if A1 is active this frame...
            if A1.status == STARTED:
                # update params
                pass
            
            # *A2* updates
            
            # if A2 is starting this frame...
            if A2.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                A2.frameNStart = frameN  # exact frame index
                A2.tStart = t  # local t and not account for scr refresh
                A2.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(A2, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'A2.started')
                # update status
                A2.status = STARTED
                A2.setAutoDraw(True)
            
            # if A2 is active this frame...
            if A2.status == STARTED:
                # update params
                pass
            
            # *A3* updates
            
            # if A3 is starting this frame...
            if A3.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                A3.frameNStart = frameN  # exact frame index
                A3.tStart = t  # local t and not account for scr refresh
                A3.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(A3, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'A3.started')
                # update status
                A3.status = STARTED
                A3.setAutoDraw(True)
            
            # if A3 is active this frame...
            if A3.status == STARTED:
                # update params
                pass
            
            # *A4* updates
            
            # if A4 is starting this frame...
            if A4.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                A4.frameNStart = frameN  # exact frame index
                A4.tStart = t  # local t and not account for scr refresh
                A4.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(A4, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'A4.started')
                # update status
                A4.status = STARTED
                A4.setAutoDraw(True)
            
            # if A4 is active this frame...
            if A4.status == STARTED:
                # update params
                pass
            
            # *A5* updates
            
            # if A5 is starting this frame...
            if A5.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                A5.frameNStart = frameN  # exact frame index
                A5.tStart = t  # local t and not account for scr refresh
                A5.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(A5, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'A5.started')
                # update status
                A5.status = STARTED
                A5.setAutoDraw(True)
            
            # if A5 is active this frame...
            if A5.status == STARTED:
                # update params
                pass
            
            # *A6* updates
            
            # if A6 is starting this frame...
            if A6.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                A6.frameNStart = frameN  # exact frame index
                A6.tStart = t  # local t and not account for scr refresh
                A6.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(A6, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'A6.started')
                # update status
                A6.status = STARTED
                A6.setAutoDraw(True)
            
            # if A6 is active this frame...
            if A6.status == STARTED:
                # update params
                pass
            
            # *A7* updates
            
            # if A7 is starting this frame...
            if A7.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                A7.frameNStart = frameN  # exact frame index
                A7.tStart = t  # local t and not account for scr refresh
                A7.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(A7, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'A7.started')
                # update status
                A7.status = STARTED
                A7.setAutoDraw(True)
            
            # if A7 is active this frame...
            if A7.status == STARTED:
                # update params
                pass
            
            # *A8* updates
            
            # if A8 is starting this frame...
            if A8.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                A8.frameNStart = frameN  # exact frame index
                A8.tStart = t  # local t and not account for scr refresh
                A8.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(A8, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'A8.started')
                # update status
                A8.status = STARTED
                A8.setAutoDraw(True)
            
            # if A8 is active this frame...
            if A8.status == STARTED:
                # update params
                pass
            
            # *B1* updates
            
            # if B1 is starting this frame...
            if B1.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                B1.frameNStart = frameN  # exact frame index
                B1.tStart = t  # local t and not account for scr refresh
                B1.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(B1, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'B1.started')
                # update status
                B1.status = STARTED
                B1.setAutoDraw(True)
            
            # if B1 is active this frame...
            if B1.status == STARTED:
                # update params
                pass
            
            # *B2* updates
            
            # if B2 is starting this frame...
            if B2.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                B2.frameNStart = frameN  # exact frame index
                B2.tStart = t  # local t and not account for scr refresh
                B2.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(B2, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'B2.started')
                # update status
                B2.status = STARTED
                B2.setAutoDraw(True)
            
            # if B2 is active this frame...
            if B2.status == STARTED:
                # update params
                pass
            
            # *B3* updates
            
            # if B3 is starting this frame...
            if B3.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                B3.frameNStart = frameN  # exact frame index
                B3.tStart = t  # local t and not account for scr refresh
                B3.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(B3, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'B3.started')
                # update status
                B3.status = STARTED
                B3.setAutoDraw(True)
            
            # if B3 is active this frame...
            if B3.status == STARTED:
                # update params
                pass
            
            # *B4* updates
            
            # if B4 is starting this frame...
            if B4.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                B4.frameNStart = frameN  # exact frame index
                B4.tStart = t  # local t and not account for scr refresh
                B4.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(B4, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'B4.started')
                # update status
                B4.status = STARTED
                B4.setAutoDraw(True)
            
            # if B4 is active this frame...
            if B4.status == STARTED:
                # update params
                pass
            
            # *B5* updates
            
            # if B5 is starting this frame...
            if B5.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                B5.frameNStart = frameN  # exact frame index
                B5.tStart = t  # local t and not account for scr refresh
                B5.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(B5, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'B5.started')
                # update status
                B5.status = STARTED
                B5.setAutoDraw(True)
            
            # if B5 is active this frame...
            if B5.status == STARTED:
                # update params
                pass
            
            # *B6* updates
            
            # if B6 is starting this frame...
            if B6.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                B6.frameNStart = frameN  # exact frame index
                B6.tStart = t  # local t and not account for scr refresh
                B6.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(B6, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'B6.started')
                # update status
                B6.status = STARTED
                B6.setAutoDraw(True)
            
            # if B6 is active this frame...
            if B6.status == STARTED:
                # update params
                pass
            
            # *B7* updates
            
            # if B7 is starting this frame...
            if B7.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                B7.frameNStart = frameN  # exact frame index
                B7.tStart = t  # local t and not account for scr refresh
                B7.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(B7, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'B7.started')
                # update status
                B7.status = STARTED
                B7.setAutoDraw(True)
            
            # if B7 is active this frame...
            if B7.status == STARTED:
                # update params
                pass
            
            # *B8* updates
            
            # if B8 is starting this frame...
            if B8.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                B8.frameNStart = frameN  # exact frame index
                B8.tStart = t  # local t and not account for scr refresh
                B8.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(B8, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'B8.started')
                # update status
                B8.status = STARTED
                B8.setAutoDraw(True)
            
            # if B8 is active this frame...
            if B8.status == STARTED:
                # update params
                pass
            
            # *C1* updates
            
            # if C1 is starting this frame...
            if C1.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                C1.frameNStart = frameN  # exact frame index
                C1.tStart = t  # local t and not account for scr refresh
                C1.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(C1, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'C1.started')
                # update status
                C1.status = STARTED
                C1.setAutoDraw(True)
            
            # if C1 is active this frame...
            if C1.status == STARTED:
                # update params
                pass
            
            # *C2* updates
            
            # if C2 is starting this frame...
            if C2.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                C2.frameNStart = frameN  # exact frame index
                C2.tStart = t  # local t and not account for scr refresh
                C2.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(C2, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'C2.started')
                # update status
                C2.status = STARTED
                C2.setAutoDraw(True)
            
            # if C2 is active this frame...
            if C2.status == STARTED:
                # update params
                pass
            
            # *C3* updates
            
            # if C3 is starting this frame...
            if C3.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                C3.frameNStart = frameN  # exact frame index
                C3.tStart = t  # local t and not account for scr refresh
                C3.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(C3, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'C3.started')
                # update status
                C3.status = STARTED
                C3.setAutoDraw(True)
            
            # if C3 is active this frame...
            if C3.status == STARTED:
                # update params
                pass
            
            # *C4* updates
            
            # if C4 is starting this frame...
            if C4.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                C4.frameNStart = frameN  # exact frame index
                C4.tStart = t  # local t and not account for scr refresh
                C4.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(C4, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'C4.started')
                # update status
                C4.status = STARTED
                C4.setAutoDraw(True)
            
            # if C4 is active this frame...
            if C4.status == STARTED:
                # update params
                pass
            
            # *C5* updates
            
            # if C5 is starting this frame...
            if C5.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                C5.frameNStart = frameN  # exact frame index
                C5.tStart = t  # local t and not account for scr refresh
                C5.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(C5, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'C5.started')
                # update status
                C5.status = STARTED
                C5.setAutoDraw(True)
            
            # if C5 is active this frame...
            if C5.status == STARTED:
                # update params
                pass
            
            # *C6* updates
            
            # if C6 is starting this frame...
            if C6.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                C6.frameNStart = frameN  # exact frame index
                C6.tStart = t  # local t and not account for scr refresh
                C6.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(C6, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'C6.started')
                # update status
                C6.status = STARTED
                C6.setAutoDraw(True)
            
            # if C6 is active this frame...
            if C6.status == STARTED:
                # update params
                pass
            
            # *C7* updates
            
            # if C7 is starting this frame...
            if C7.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                C7.frameNStart = frameN  # exact frame index
                C7.tStart = t  # local t and not account for scr refresh
                C7.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(C7, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'C7.started')
                # update status
                C7.status = STARTED
                C7.setAutoDraw(True)
            
            # if C7 is active this frame...
            if C7.status == STARTED:
                # update params
                pass
            
            # *C8* updates
            
            # if C8 is starting this frame...
            if C8.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                C8.frameNStart = frameN  # exact frame index
                C8.tStart = t  # local t and not account for scr refresh
                C8.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(C8, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'C8.started')
                # update status
                C8.status = STARTED
                C8.setAutoDraw(True)
            
            # if C8 is active this frame...
            if C8.status == STARTED:
                # update params
                pass
            
            # *D1* updates
            
            # if D1 is starting this frame...
            if D1.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                D1.frameNStart = frameN  # exact frame index
                D1.tStart = t  # local t and not account for scr refresh
                D1.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(D1, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'D1.started')
                # update status
                D1.status = STARTED
                D1.setAutoDraw(True)
            
            # if D1 is active this frame...
            if D1.status == STARTED:
                # update params
                pass
            
            # *D2* updates
            
            # if D2 is starting this frame...
            if D2.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                D2.frameNStart = frameN  # exact frame index
                D2.tStart = t  # local t and not account for scr refresh
                D2.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(D2, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'D2.started')
                # update status
                D2.status = STARTED
                D2.setAutoDraw(True)
            
            # if D2 is active this frame...
            if D2.status == STARTED:
                # update params
                pass
            
            # *D3* updates
            
            # if D3 is starting this frame...
            if D3.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                D3.frameNStart = frameN  # exact frame index
                D3.tStart = t  # local t and not account for scr refresh
                D3.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(D3, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'D3.started')
                # update status
                D3.status = STARTED
                D3.setAutoDraw(True)
            
            # if D3 is active this frame...
            if D3.status == STARTED:
                # update params
                pass
            
            # *D4* updates
            
            # if D4 is starting this frame...
            if D4.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                D4.frameNStart = frameN  # exact frame index
                D4.tStart = t  # local t and not account for scr refresh
                D4.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(D4, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'D4.started')
                # update status
                D4.status = STARTED
                D4.setAutoDraw(True)
            
            # if D4 is active this frame...
            if D4.status == STARTED:
                # update params
                pass
            
            # *D5* updates
            
            # if D5 is starting this frame...
            if D5.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                D5.frameNStart = frameN  # exact frame index
                D5.tStart = t  # local t and not account for scr refresh
                D5.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(D5, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'D5.started')
                # update status
                D5.status = STARTED
                D5.setAutoDraw(True)
            
            # if D5 is active this frame...
            if D5.status == STARTED:
                # update params
                pass
            
            # *D6* updates
            
            # if D6 is starting this frame...
            if D6.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                D6.frameNStart = frameN  # exact frame index
                D6.tStart = t  # local t and not account for scr refresh
                D6.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(D6, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'D6.started')
                # update status
                D6.status = STARTED
                D6.setAutoDraw(True)
            
            # if D6 is active this frame...
            if D6.status == STARTED:
                # update params
                pass
            
            # *D7* updates
            
            # if D7 is starting this frame...
            if D7.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                D7.frameNStart = frameN  # exact frame index
                D7.tStart = t  # local t and not account for scr refresh
                D7.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(D7, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'D7.started')
                # update status
                D7.status = STARTED
                D7.setAutoDraw(True)
            
            # if D7 is active this frame...
            if D7.status == STARTED:
                # update params
                pass
            
            # *D8* updates
            
            # if D8 is starting this frame...
            if D8.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                D8.frameNStart = frameN  # exact frame index
                D8.tStart = t  # local t and not account for scr refresh
                D8.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(D8, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'D8.started')
                # update status
                D8.status = STARTED
                D8.setAutoDraw(True)
            
            # if D8 is active this frame...
            if D8.status == STARTED:
                # update params
                pass
            
            # *E1* updates
            
            # if E1 is starting this frame...
            if E1.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                E1.frameNStart = frameN  # exact frame index
                E1.tStart = t  # local t and not account for scr refresh
                E1.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(E1, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'E1.started')
                # update status
                E1.status = STARTED
                E1.setAutoDraw(True)
            
            # if E1 is active this frame...
            if E1.status == STARTED:
                # update params
                pass
            
            # *E2* updates
            
            # if E2 is starting this frame...
            if E2.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                E2.frameNStart = frameN  # exact frame index
                E2.tStart = t  # local t and not account for scr refresh
                E2.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(E2, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'E2.started')
                # update status
                E2.status = STARTED
                E2.setAutoDraw(True)
            
            # if E2 is active this frame...
            if E2.status == STARTED:
                # update params
                pass
            
            # *E3* updates
            
            # if E3 is starting this frame...
            if E3.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                E3.frameNStart = frameN  # exact frame index
                E3.tStart = t  # local t and not account for scr refresh
                E3.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(E3, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'E3.started')
                # update status
                E3.status = STARTED
                E3.setAutoDraw(True)
            
            # if E3 is active this frame...
            if E3.status == STARTED:
                # update params
                pass
            
            # *E4* updates
            
            # if E4 is starting this frame...
            if E4.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                E4.frameNStart = frameN  # exact frame index
                E4.tStart = t  # local t and not account for scr refresh
                E4.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(E4, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'E4.started')
                # update status
                E4.status = STARTED
                E4.setAutoDraw(True)
            
            # if E4 is active this frame...
            if E4.status == STARTED:
                # update params
                pass
            
            # *E5* updates
            
            # if E5 is starting this frame...
            if E5.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                E5.frameNStart = frameN  # exact frame index
                E5.tStart = t  # local t and not account for scr refresh
                E5.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(E5, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'E5.started')
                # update status
                E5.status = STARTED
                E5.setAutoDraw(True)
            
            # if E5 is active this frame...
            if E5.status == STARTED:
                # update params
                pass
            
            # *E6* updates
            
            # if E6 is starting this frame...
            if E6.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                E6.frameNStart = frameN  # exact frame index
                E6.tStart = t  # local t and not account for scr refresh
                E6.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(E6, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'E6.started')
                # update status
                E6.status = STARTED
                E6.setAutoDraw(True)
            
            # if E6 is active this frame...
            if E6.status == STARTED:
                # update params
                pass
            
            # *E7* updates
            
            # if E7 is starting this frame...
            if E7.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                E7.frameNStart = frameN  # exact frame index
                E7.tStart = t  # local t and not account for scr refresh
                E7.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(E7, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'E7.started')
                # update status
                E7.status = STARTED
                E7.setAutoDraw(True)
            
            # if E7 is active this frame...
            if E7.status == STARTED:
                # update params
                pass
            
            # *E8* updates
            
            # if E8 is starting this frame...
            if E8.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                E8.frameNStart = frameN  # exact frame index
                E8.tStart = t  # local t and not account for scr refresh
                E8.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(E8, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'E8.started')
                # update status
                E8.status = STARTED
                E8.setAutoDraw(True)
            
            # if E8 is active this frame...
            if E8.status == STARTED:
                # update params
                pass
            
            # *F1* updates
            
            # if F1 is starting this frame...
            if F1.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                F1.frameNStart = frameN  # exact frame index
                F1.tStart = t  # local t and not account for scr refresh
                F1.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(F1, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'F1.started')
                # update status
                F1.status = STARTED
                F1.setAutoDraw(True)
            
            # if F1 is active this frame...
            if F1.status == STARTED:
                # update params
                pass
            
            # *F2* updates
            
            # if F2 is starting this frame...
            if F2.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                F2.frameNStart = frameN  # exact frame index
                F2.tStart = t  # local t and not account for scr refresh
                F2.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(F2, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'F2.started')
                # update status
                F2.status = STARTED
                F2.setAutoDraw(True)
            
            # if F2 is active this frame...
            if F2.status == STARTED:
                # update params
                pass
            
            # *F3* updates
            
            # if F3 is starting this frame...
            if F3.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                F3.frameNStart = frameN  # exact frame index
                F3.tStart = t  # local t and not account for scr refresh
                F3.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(F3, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'F3.started')
                # update status
                F3.status = STARTED
                F3.setAutoDraw(True)
            
            # if F3 is active this frame...
            if F3.status == STARTED:
                # update params
                pass
            
            # *F4* updates
            
            # if F4 is starting this frame...
            if F4.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                F4.frameNStart = frameN  # exact frame index
                F4.tStart = t  # local t and not account for scr refresh
                F4.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(F4, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'F4.started')
                # update status
                F4.status = STARTED
                F4.setAutoDraw(True)
            
            # if F4 is active this frame...
            if F4.status == STARTED:
                # update params
                pass
            
            # *F5* updates
            
            # if F5 is starting this frame...
            if F5.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                F5.frameNStart = frameN  # exact frame index
                F5.tStart = t  # local t and not account for scr refresh
                F5.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(F5, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'F5.started')
                # update status
                F5.status = STARTED
                F5.setAutoDraw(True)
            
            # if F5 is active this frame...
            if F5.status == STARTED:
                # update params
                pass
            
            # *F6* updates
            
            # if F6 is starting this frame...
            if F6.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                F6.frameNStart = frameN  # exact frame index
                F6.tStart = t  # local t and not account for scr refresh
                F6.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(F6, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'F6.started')
                # update status
                F6.status = STARTED
                F6.setAutoDraw(True)
            
            # if F6 is active this frame...
            if F6.status == STARTED:
                # update params
                pass
            
            # *F7* updates
            
            # if F7 is starting this frame...
            if F7.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                F7.frameNStart = frameN  # exact frame index
                F7.tStart = t  # local t and not account for scr refresh
                F7.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(F7, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'F7.started')
                # update status
                F7.status = STARTED
                F7.setAutoDraw(True)
            
            # if F7 is active this frame...
            if F7.status == STARTED:
                # update params
                pass
            
            # *F8* updates
            
            # if F8 is starting this frame...
            if F8.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                F8.frameNStart = frameN  # exact frame index
                F8.tStart = t  # local t and not account for scr refresh
                F8.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(F8, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'F8.started')
                # update status
                F8.status = STARTED
                F8.setAutoDraw(True)
            
            # if F8 is active this frame...
            if F8.status == STARTED:
                # update params
                pass
         # *horizontal_line* updates
            
            # if horizontal_line is starting this frame...
            if horizontal_line.status == NOT_STARTED and tThisFlip >= 2.65   -frameTolerance:
                # keep track of start time/frame for later
                horizontal_line.frameNStart = frameN  # exact frame index
                horizontal_line.tStart = t  # local t and not account for scr refresh
                horizontal_line.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(horizontal_line, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'horizontal_line.started')
                # update status
                horizontal_line.status = STARTED
                horizontal_line.setAutoDraw(True)
            
            # if horizontal_line is active this frame...
            if horizontal_line.status == STARTED:
                # update params
                pass       
            # *S1* updates
            
            # if S1 is starting this frame...
            if S1.status == NOT_STARTED and tThisFlip >= 2-frameTolerance:
                # keep track of start time/frame for later
                S1.frameNStart = frameN  # exact frame index
                S1.tStart = t  # local t and not account for scr refresh
                S1.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(S1, 'tStartRefresh')  # time at next scr refresh
		# add timestamp to datafile
                thisExp.timestampOnFlip(win, 'S1.started')
                # update status
                S1.status = STARTED
                S1.setAutoDraw(True)
            
            # if S1 is active this frame...
            if S1.status == STARTED:
                # update params
                pass
            
            # if S1 is stopping this frame...
            if S1.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > S1.tStartRefresh + 0.5-frameTolerance:
                    # keep track of stop time/frame for later
                    S1.tStop = t  # not accounting for scr refresh
                    S1.frameNStop = frameN  # exact frame index
 		    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'S1.stopped')
                    # update status
                    S1.status = FINISHED
                    S1.setAutoDraw(False)
            
            # *S2* updates
            
            # if S2 is starting this frame...
            if S2.status == NOT_STARTED and tThisFlip >= 2-frameTolerance:
                # keep track of start time/frame for later
                S2.frameNStart = frameN  # exact frame index
                S2.tStart = t  # local t and not account for scr refresh
                S2.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(S2, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'S2.started')
                # update status
                S2.status = STARTED
                S2.setAutoDraw(True)
            
            # if S2 is active this frame...
            if S2.status == STARTED:
                # update params
                pass
            
            # if S2 is stopping this frame...
            if S2.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > S2.tStartRefresh + 0.5-frameTolerance:
                    # keep track of stop time/frame for later
                    S2.tStop = t  # not accounting for scr refresh
                    S2.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'S2.stopped')
                    # update status
                    S2.status = FINISHED
                    S2.setAutoDraw(False)
            
            # *S3* updates
            
            # if S3 is starting this frame...
            if S3.status == NOT_STARTED and tThisFlip >= 2-frameTolerance:
                # keep track of start time/frame for later
                S3.frameNStart = frameN  # exact frame index
                S3.tStart = t  # local t and not account for scr refresh
                S3.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(S3, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'S3.started')
                # update status
                S3.status = STARTED
                S3.setAutoDraw(True)
            
            # if S3 is active this frame...
            if S3.status == STARTED:
                # update params
                pass
            
            # if S3 is stopping this frame...
            if S3.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > S3.tStartRefresh + 0.5-frameTolerance:
                    # keep track of stop time/frame for later
                    S3.tStop = t  # not accounting for scr refresh
                    S3.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'S3.stopped')
                    # update status
                    S3.status = FINISHED
                    S3.setAutoDraw(False)
            # *S4* updates
            
            # if S4 is starting this frame...
            if S4.status == NOT_STARTED and tThisFlip >= 2-frameTolerance:
                # keep track of start time/frame for later
                S4.frameNStart = frameN  # exact frame index
                S4.tStart = t  # local t and not account for scr refresh
                S4.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(S4, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'S4.started')
                # update status
                S4.status = STARTED
                S4.setAutoDraw(True)
            
            # if S4 is active this frame...
            if S4.status == STARTED:
                # update params
                pass
            
            # if S4 is stopping this frame...
            if S4.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > S4.tStartRefresh + 0.5-frameTolerance:
                    # keep track of stop time/frame for later
                    S4.tStop = t  # not accounting for scr refresh
                    S4.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'S4.stopped')
                    # update status
                    S4.status = FINISHED
                    S4.setAutoDraw(False)
            # *A1_Mask* updates
            
            # if A1_Mask is starting this frame...
            if A1_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                A1_Mask.frameNStart = frameN  # exact frame index
                A1_Mask.tStart = t  # local t and not account for scr refresh
                A1_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(A1_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'A1_Mask.started')
                # update status
                A1_Mask.status = STARTED
                A1_Mask.setAutoDraw(True)
            
            # if A1_Mask is active this frame...
            if A1_Mask.status == STARTED:
                # update params
                pass
            
            # if A1_Mask is stopping this frame...
            if A1_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > A1_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    A1_Mask.tStop = t  # not accounting for scr refresh
                    A1_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'A1_Mask.stopped')
                    # update status
                    A1_Mask.status = FINISHED
                    A1_Mask.setAutoDraw(False)
            
            # *A2_Mask* updates
            
            # if A2_Mask is starting this frame...
            if A2_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                A2_Mask.frameNStart = frameN  # exact frame index
                A2_Mask.tStart = t  # local t and not account for scr refresh
                A2_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(A2_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'A2_Mask.started')
                # update status
                A2_Mask.status = STARTED
                A2_Mask.setAutoDraw(True)
            
            # if A2_Mask is active this frame...
            if A2_Mask.status == STARTED:
                # update params
                pass
            
            # if A2_Mask is stopping this frame...
            if A2_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > A2_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    A2_Mask.tStop = t  # not accounting for scr refresh
                    A2_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'A2_Mask.stopped')
                    # update status
                    A2_Mask.status = FINISHED
                    A2_Mask.setAutoDraw(False)
            
            # *A3_Mask* updates
            
            # if A3_Mask is starting this frame...
            if A3_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                A3_Mask.frameNStart = frameN  # exact frame index
                A3_Mask.tStart = t  # local t and not account for scr refresh
                A3_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(A3_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'A3_Mask.started')
                # update status
                A3_Mask.status = STARTED
                A3_Mask.setAutoDraw(True)
            
            # if A3_Mask is active this frame...
            if A3_Mask.status == STARTED:
                # update params
                pass
            
            # if A3_Mask is stopping this frame...
            if A3_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > A3_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    A3_Mask.tStop = t  # not accounting for scr refresh
                    A3_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'A3_Mask.stopped')
                    # update status
                    A3_Mask.status = FINISHED
                    A3_Mask.setAutoDraw(False)
            
            # *A4_Mask* updates
            
            # if A4_Mask is starting this frame...
            if A4_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                A4_Mask.frameNStart = frameN  # exact frame index
                A4_Mask.tStart = t  # local t and not account for scr refresh
                A4_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(A4_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'A4_Mask.started')
                # update status
                A4_Mask.status = STARTED
                A4_Mask.setAutoDraw(True)
            
            # if A4_Mask is active this frame...
            if A4_Mask.status == STARTED:
                # update params
                pass
            
            # if A4_Mask is stopping this frame...
            if A4_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > A4_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    A4_Mask.tStop = t  # not accounting for scr refresh
                    A4_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'A4_Mask.stopped')
                    # update status
                    A4_Mask.status = FINISHED
                    A4_Mask.setAutoDraw(False)
            
            # *A5_Mask* updates
            
            # if A5_Mask is starting this frame...
            if A5_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                A5_Mask.frameNStart = frameN  # exact frame index
                A5_Mask.tStart = t  # local t and not account for scr refresh
                A5_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(A5_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'A5_Mask.started')
                # update status
                A5_Mask.status = STARTED
                A5_Mask.setAutoDraw(True)
            
            # if A5_Mask is active this frame...
            if A5_Mask.status == STARTED:
                # update params
                pass
            
            # if A5_Mask is stopping this frame...
            if A5_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > A5_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    A5_Mask.tStop = t  # not accounting for scr refresh
                    A5_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'A5_Mask.stopped')
                    # update status
                    A5_Mask.status = FINISHED
                    A5_Mask.setAutoDraw(False)
            
            # *A6_Mask* updates
            
            # if A6_Mask is starting this frame...
            if A6_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                A6_Mask.frameNStart = frameN  # exact frame index
                A6_Mask.tStart = t  # local t and not account for scr refresh
                A6_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(A6_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'A6_Mask.started')
                # update status
                A6_Mask.status = STARTED
                A6_Mask.setAutoDraw(True)
            
            # if A6_Mask is active this frame...
            if A6_Mask.status == STARTED:
                # update params
                pass
            
            # if A6_Mask is stopping this frame...
            if A6_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > A6_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    A6_Mask.tStop = t  # not accounting for scr refresh
                    A6_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'A6_Mask.stopped')
                    # update status
                    A6_Mask.status = FINISHED
                    A6_Mask.setAutoDraw(False)
            
            # *A7_Mask* updates
            
            # if A7_Mask is starting this frame...
            if A7_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                A7_Mask.frameNStart = frameN  # exact frame index
                A7_Mask.tStart = t  # local t and not account for scr refresh
                A7_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(A7_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'A7_Mask.started')
                # update status
                A7_Mask.status = STARTED
                A7_Mask.setAutoDraw(True)
            
            # if A7_Mask is active this frame...
            if A7_Mask.status == STARTED:
                # update params
                pass
            
            # if A7_Mask is stopping this frame...
            if A7_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > A7_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    A7_Mask.tStop = t  # not accounting for scr refresh
                    A7_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'A7_Mask.stopped')
                    # update status
                    A7_Mask.status = FINISHED
                    A7_Mask.setAutoDraw(False)
            
            # *A8_Mask* updates
            
            # if A8_Mask is starting this frame...
            if A8_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                A8_Mask.frameNStart = frameN  # exact frame index
                A8_Mask.tStart = t  # local t and not account for scr refresh
                A8_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(A8_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'A8_Mask.started')
                # update status
                A8_Mask.status = STARTED
                A8_Mask.setAutoDraw(True)
            
            # if A8_Mask is active this frame...
            if A8_Mask.status == STARTED:
                # update params
                pass
            
            # if A8_Mask is stopping this frame...
            if A8_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > A8_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    A8_Mask.tStop = t  # not accounting for scr refresh
                    A8_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'A8_Mask.stopped')
                    # update status
                    A8_Mask.status = FINISHED
                    A8_Mask.setAutoDraw(False)
            
            # *B1_Mask* updates
            
            # if B1_Mask is starting this frame...
            if B1_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                B1_Mask.frameNStart = frameN  # exact frame index
                B1_Mask.tStart = t  # local t and not account for scr refresh
                B1_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(B1_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'B1_Mask.started')
                # update status
                B1_Mask.status = STARTED
                B1_Mask.setAutoDraw(True)
            
            # if B1_Mask is active this frame...
            if B1_Mask.status == STARTED:
                # update params
                pass
            
            # if B1_Mask is stopping this frame...
            if B1_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > B1_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    B1_Mask.tStop = t  # not accounting for scr refresh
                    B1_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'B1_Mask.stopped')
                    # update status
                    B1_Mask.status = FINISHED
                    B1_Mask.setAutoDraw(False)
            
            # *B2_Mask* updates
            
            # if B2_Mask is starting this frame...
            if B2_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                B2_Mask.frameNStart = frameN  # exact frame index
                B2_Mask.tStart = t  # local t and not account for scr refresh
                B2_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(B2_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'B2_Mask.started')
                # update status
                B2_Mask.status = STARTED
                B2_Mask.setAutoDraw(True)
            
            # if B2_Mask is active this frame...
            if B2_Mask.status == STARTED:
                # update params
                pass
            
            # if B2_Mask is stopping this frame...
            if B2_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > B2_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    B2_Mask.tStop = t  # not accounting for scr refresh
                    B2_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'B2_Mask.stopped')
                    # update status
                    B2_Mask.status = FINISHED
                    B2_Mask.setAutoDraw(False)
            
            # *B3_Mask* updates
            
            # if B3_Mask is starting this frame...
            if B3_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                B3_Mask.frameNStart = frameN  # exact frame index
                B3_Mask.tStart = t  # local t and not account for scr refresh
                B3_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(B3_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'B3_Mask.started')
                # update status
                B3_Mask.status = STARTED
                B3_Mask.setAutoDraw(True)
            
            # if B3_Mask is active this frame...
            if B3_Mask.status == STARTED:
                # update params
                pass
            
            # if B3_Mask is stopping this frame...
            if B3_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > B3_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    B3_Mask.tStop = t  # not accounting for scr refresh
                    B3_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'B3_Mask.stopped')
                    # update status
                    B3_Mask.status = FINISHED
                    B3_Mask.setAutoDraw(False)
            
            # *B4_Mask* updates
            
            # if B4_Mask is starting this frame...
            if B4_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                B4_Mask.frameNStart = frameN  # exact frame index
                B4_Mask.tStart = t  # local t and not account for scr refresh
                B4_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(B4_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'B4_Mask.started')
                # update status
                B4_Mask.status = STARTED
                B4_Mask.setAutoDraw(True)
            
            # if B4_Mask is active this frame...
            if B4_Mask.status == STARTED:
                # update params
                pass
            
            # if B4_Mask is stopping this frame...
            if B4_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > B4_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    B4_Mask.tStop = t  # not accounting for scr refresh
                    B4_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'B4_Mask.stopped')
                    # update status
                    B4_Mask.status = FINISHED
                    B4_Mask.setAutoDraw(False)
            
            # *B5_Mask* updates
            
            # if B5_Mask is starting this frame...
            if B5_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                B5_Mask.frameNStart = frameN  # exact frame index
                B5_Mask.tStart = t  # local t and not account for scr refresh
                B5_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(B5_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'B5_Mask.started')
                # update status
                B5_Mask.status = STARTED
                B5_Mask.setAutoDraw(True)
            
            # if B5_Mask is active this frame...
            if B5_Mask.status == STARTED:
                # update params
                pass
            
            # if B5_Mask is stopping this frame...
            if B5_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > B5_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    B5_Mask.tStop = t  # not accounting for scr refresh
                    B5_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'B5_Mask.stopped')
                    # update status
                    B5_Mask.status = FINISHED
                    B5_Mask.setAutoDraw(False)
            
            # *B6_Mask* updates
            
            # if B6_Mask is starting this frame...
            if B6_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                B6_Mask.frameNStart = frameN  # exact frame index
                B6_Mask.tStart = t  # local t and not account for scr refresh
                B6_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(B6_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'B6_Mask.started')
                # update status
                B6_Mask.status = STARTED
                B6_Mask.setAutoDraw(True)
            
            # if B6_Mask is active this frame...
            if B6_Mask.status == STARTED:
                # update params
                pass
            
            # if B6_Mask is stopping this frame...
            if B6_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > B6_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    B6_Mask.tStop = t  # not accounting for scr refresh
                    B6_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'B6_Mask.stopped')
                    # update status
                    B6_Mask.status = FINISHED
                    B6_Mask.setAutoDraw(False)
            
            # *B7_Mask* updates
            
            # if B7_Mask is starting this frame...
            if B7_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                B7_Mask.frameNStart = frameN  # exact frame index
                B7_Mask.tStart = t  # local t and not account for scr refresh
                B7_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(B7_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'B7_Mask.started')
                # update status
                B7_Mask.status = STARTED
                B7_Mask.setAutoDraw(True)
            
            # if B7_Mask is active this frame...
            if B7_Mask.status == STARTED:
                # update params
                pass
            
            # if B7_Mask is stopping this frame...
            if B7_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > B7_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    B7_Mask.tStop = t  # not accounting for scr refresh
                    B7_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'B7_Mask.stopped')
                    # update status
                    B7_Mask.status = FINISHED
                    B7_Mask.setAutoDraw(False)
            
            # *B8_Mask* updates
            
            # if B8_Mask is starting this frame...
            if B8_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                B8_Mask.frameNStart = frameN  # exact frame index
                B8_Mask.tStart = t  # local t and not account for scr refresh
                B8_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(B8_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'B8_Mask.started')
                # update status
                B8_Mask.status = STARTED
                B8_Mask.setAutoDraw(True)
            
            # if B8_Mask is active this frame...
            if B8_Mask.status == STARTED:
                # update params
                pass
            
            # if B8_Mask is stopping this frame...
            if B8_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > B8_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    B8_Mask.tStop = t  # not accounting for scr refresh
                    B8_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'B8_Mask.stopped')
                    # update status
                    B8_Mask.status = FINISHED
                    B8_Mask.setAutoDraw(False)
            
            # *C1_Mask* updates
            
            # if C1_Mask is starting this frame...
            if C1_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                C1_Mask.frameNStart = frameN  # exact frame index
                C1_Mask.tStart = t  # local t and not account for scr refresh
                C1_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(C1_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'C1_Mask.started')
                # update status
                C1_Mask.status = STARTED
                C1_Mask.setAutoDraw(True)
            
            # if C1_Mask is active this frame...
            if C1_Mask.status == STARTED:
                # update params
                pass
            
            # if C1_Mask is stopping this frame...
            if C1_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > C1_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    C1_Mask.tStop = t  # not accounting for scr refresh
                    C1_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'C1_Mask.stopped')
                    # update status
                    C1_Mask.status = FINISHED
                    C1_Mask.setAutoDraw(False)
            
            # *C2_Mask* updates
            
            # if C2_Mask is starting this frame...
            if C2_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                C2_Mask.frameNStart = frameN  # exact frame index
                C2_Mask.tStart = t  # local t and not account for scr refresh
                C2_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(C2_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'C2_Mask.started')
                # update status
                C2_Mask.status = STARTED
                C2_Mask.setAutoDraw(True)
            
            # if C2_Mask is active this frame...
            if C2_Mask.status == STARTED:
                # update params
                pass
            
            # if C2_Mask is stopping this frame...
            if C2_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > C2_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    C2_Mask.tStop = t  # not accounting for scr refresh
                    C2_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'C2_Mask.stopped')
                    # update status
                    C2_Mask.status = FINISHED
                    C2_Mask.setAutoDraw(False)
            
            # *C3_Mask* updates
            
            # if C3_Mask is starting this frame...
            if C3_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                C3_Mask.frameNStart = frameN  # exact frame index
                C3_Mask.tStart = t  # local t and not account for scr refresh
                C3_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(C3_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'C3_Mask.started')
                # update status
                C3_Mask.status = STARTED
                C3_Mask.setAutoDraw(True)
            
            # if C3_Mask is active this frame...
            if C3_Mask.status == STARTED:
                # update params
                pass
            
            # if C3_Mask is stopping this frame...
            if C3_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > C3_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    C3_Mask.tStop = t  # not accounting for scr refresh
                    C3_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'C3_Mask.stopped')
                    # update status
                    C3_Mask.status = FINISHED
                    C3_Mask.setAutoDraw(False)
            
            # *C4_Mask* updates
            
            # if C4_Mask is starting this frame...
            if C4_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                C4_Mask.frameNStart = frameN  # exact frame index
                C4_Mask.tStart = t  # local t and not account for scr refresh
                C4_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(C4_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'C4_Mask.started')
                # update status
                C4_Mask.status = STARTED
                C4_Mask.setAutoDraw(True)
            
            # if C4_Mask is active this frame...
            if C4_Mask.status == STARTED:
                # update params
                pass
            
            # if C4_Mask is stopping this frame...
            if C4_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > C4_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    C4_Mask.tStop = t  # not accounting for scr refresh
                    C4_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'C4_Mask.stopped')
                    # update status
                    C4_Mask.status = FINISHED
                    C4_Mask.setAutoDraw(False)
            
            # *C5_Mask* updates
            
            # if C5_Mask is starting this frame...
            if C5_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                C5_Mask.frameNStart = frameN  # exact frame index
                C5_Mask.tStart = t  # local t and not account for scr refresh
                C5_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(C5_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'C5_Mask.started')
                # update status
                C5_Mask.status = STARTED
                C5_Mask.setAutoDraw(True)
            
            # if C5_Mask is active this frame...
            if C5_Mask.status == STARTED:
                # update params
                pass
            
            # if C5_Mask is stopping this frame...
            if C5_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > C5_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    C5_Mask.tStop = t  # not accounting for scr refresh
                    C5_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'C5_Mask.stopped')
                    # update status
                    C5_Mask.status = FINISHED
                    C5_Mask.setAutoDraw(False)
            
            # *C6_Mask* updates
            
            # if C6_Mask is starting this frame...
            if C6_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                C6_Mask.frameNStart = frameN  # exact frame index
                C6_Mask.tStart = t  # local t and not account for scr refresh
                C6_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(C6_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'C6_Mask.started')
                # update status
                C6_Mask.status = STARTED
                C6_Mask.setAutoDraw(True)
            
            # if C6_Mask is active this frame...
            if C6_Mask.status == STARTED:
                # update params
                pass
            
            # if C6_Mask is stopping this frame...
            if C6_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > C6_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    C6_Mask.tStop = t  # not accounting for scr refresh
                    C6_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'C6_Mask.stopped')
                    # update status
                    C6_Mask.status = FINISHED
                    C6_Mask.setAutoDraw(False)
            
            # *C7_Mask* updates
            
            # if C7_Mask is starting this frame...
            if C7_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                C7_Mask.frameNStart = frameN  # exact frame index
                C7_Mask.tStart = t  # local t and not account for scr refresh
                C7_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(C7_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'C7_Mask.started')
                # update status
                C7_Mask.status = STARTED
                C7_Mask.setAutoDraw(True)
            
            # if C7_Mask is active this frame...
            if C7_Mask.status == STARTED:
                # update params
                pass
            
            # if C7_Mask is stopping this frame...
            if C7_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > C7_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    C7_Mask.tStop = t  # not accounting for scr refresh
                    C7_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'C7_Mask.stopped')
                    # update status
                    C7_Mask.status = FINISHED
                    C7_Mask.setAutoDraw(False)
            
            # *C8_Mask* updates
            
            # if C8_Mask is starting this frame...
            if C8_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                C8_Mask.frameNStart = frameN  # exact frame index
                C8_Mask.tStart = t  # local t and not account for scr refresh
                C8_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(C8_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'C8_Mask.started')
                # update status
                C8_Mask.status = STARTED
                C8_Mask.setAutoDraw(True)
            
            # if C8_Mask is active this frame...
            if C8_Mask.status == STARTED:
                # update params
                pass
            
            # if C8_Mask is stopping this frame...
            if C8_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > C8_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    C8_Mask.tStop = t  # not accounting for scr refresh
                    C8_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'C8_Mask.stopped')
                    # update status
                    C8_Mask.status = FINISHED
                    C8_Mask.setAutoDraw(False)
            
            # *D1_Mask* updates
            
            # if D1_Mask is starting this frame...
            if D1_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                D1_Mask.frameNStart = frameN  # exact frame index
                D1_Mask.tStart = t  # local t and not account for scr refresh
                D1_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(D1_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'D1_Mask.started')
                # update status
                D1_Mask.status = STARTED
                D1_Mask.setAutoDraw(True)
            
            # if D1_Mask is active this frame...
            if D1_Mask.status == STARTED:
                # update params
                pass
            
            # if D1_Mask is stopping this frame...
            if D1_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > D1_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    D1_Mask.tStop = t  # not accounting for scr refresh
                    D1_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'D1_Mask.stopped')
                    # update status
                    D1_Mask.status = FINISHED
                    D1_Mask.setAutoDraw(False)
            
            # *D2_Mask* updates
            
            # if D2_Mask is starting this frame...
            if D2_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                D2_Mask.frameNStart = frameN  # exact frame index
                D2_Mask.tStart = t  # local t and not account for scr refresh
                D2_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(D2_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'D2_Mask.started')
                # update status
                D2_Mask.status = STARTED
                D2_Mask.setAutoDraw(True)
            
            # if D2_Mask is active this frame...
            if D2_Mask.status == STARTED:
                # update params
                pass
            
            # if D2_Mask is stopping this frame...
            if D2_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > D2_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    D2_Mask.tStop = t  # not accounting for scr refresh
                    D2_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'D2_Mask.stopped')
                    # update status
                    D2_Mask.status = FINISHED
                    D2_Mask.setAutoDraw(False)
            
            # *D3_Mask* updates
            
            # if D3_Mask is starting this frame...
            if D3_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                D3_Mask.frameNStart = frameN  # exact frame index
                D3_Mask.tStart = t  # local t and not account for scr refresh
                D3_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(D3_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'D3_Mask.started')
                # update status
                D3_Mask.status = STARTED
                D3_Mask.setAutoDraw(True)
            
            # if D3_Mask is active this frame...
            if D3_Mask.status == STARTED:
                # update params
                pass
            
            # if D3_Mask is stopping this frame...
            if D3_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > D3_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    D3_Mask.tStop = t  # not accounting for scr refresh
                    D3_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'D3_Mask.stopped')
                    # update status
                    D3_Mask.status = FINISHED
                    D3_Mask.setAutoDraw(False)
            
            # *D4_Mask* updates
            
            # if D4_Mask is starting this frame...
            if D4_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                D4_Mask.frameNStart = frameN  # exact frame index
                D4_Mask.tStart = t  # local t and not account for scr refresh
                D4_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(D4_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'D4_Mask.started')
                # update status
                D4_Mask.status = STARTED
                D4_Mask.setAutoDraw(True)
            
            # if D4_Mask is active this frame...
            if D4_Mask.status == STARTED:
                # update params
                pass
            
            # if D4_Mask is stopping this frame...
            if D4_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > D4_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    D4_Mask.tStop = t  # not accounting for scr refresh
                    D4_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'D4_Mask.stopped')
                    # update status
                    D4_Mask.status = FINISHED
                    D4_Mask.setAutoDraw(False)
            
            # *D5_Mask* updates
            
            # if D5_Mask is starting this frame...
            if D5_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                D5_Mask.frameNStart = frameN  # exact frame index
                D5_Mask.tStart = t  # local t and not account for scr refresh
                D5_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(D5_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'D5_Mask.started')
                # update status
                D5_Mask.status = STARTED
                D5_Mask.setAutoDraw(True)
            
            # if D5_Mask is active this frame...
            if D5_Mask.status == STARTED:
                # update params
                pass
            
            # if D5_Mask is stopping this frame...
            if D5_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > D5_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    D5_Mask.tStop = t  # not accounting for scr refresh
                    D5_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'D5_Mask.stopped')
                    # update status
                    D5_Mask.status = FINISHED
                    D5_Mask.setAutoDraw(False)
            
            # *D6_Mask* updates
            
            # if D6_Mask is starting this frame...
            if D6_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                D6_Mask.frameNStart = frameN  # exact frame index
                D6_Mask.tStart = t  # local t and not account for scr refresh
                D6_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(D6_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'D6_Mask.started')
                # update status
                D6_Mask.status = STARTED
                D6_Mask.setAutoDraw(True)
            
            # if D6_Mask is active this frame...
            if D6_Mask.status == STARTED:
                # update params
                pass
            
            # if D6_Mask is stopping this frame...
            if D6_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > D6_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    D6_Mask.tStop = t  # not accounting for scr refresh
                    D6_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'D6_Mask.stopped')
                    # update status
                    D6_Mask.status = FINISHED
                    D6_Mask.setAutoDraw(False)
            
            # *D7_Mask* updates
            
            # if D7_Mask is starting this frame...
            if D7_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                D7_Mask.frameNStart = frameN  # exact frame index
                D7_Mask.tStart = t  # local t and not account for scr refresh
                D7_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(D7_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'D7_Mask.started')
                # update status
                D7_Mask.status = STARTED
                D7_Mask.setAutoDraw(True)
            
            # if D7_Mask is active this frame...
            if D7_Mask.status == STARTED:
                # update params
                pass
            
            # if D7_Mask is stopping this frame...
            if D7_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > D7_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    D7_Mask.tStop = t  # not accounting for scr refresh
                    D7_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'D7_Mask.stopped')
                    # update status
                    D7_Mask.status = FINISHED
                    D7_Mask.setAutoDraw(False)
            
            # *D8_Mask* updates
            
            # if D8_Mask is starting this frame...
            if D8_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                D8_Mask.frameNStart = frameN  # exact frame index
                D8_Mask.tStart = t  # local t and not account for scr refresh
                D8_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(D8_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'D8_Mask.started')
                # update status
                D8_Mask.status = STARTED
                D8_Mask.setAutoDraw(True)
            
            # if D8_Mask is active this frame...
            if D8_Mask.status == STARTED:
                # update params
                pass
            
            # if D8_Mask is stopping this frame...
            if D8_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > D8_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    D8_Mask.tStop = t  # not accounting for scr refresh
                    D8_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'D8_Mask.stopped')
                    # update status
                    D8_Mask.status = FINISHED
                    D8_Mask.setAutoDraw(False)
            
            # *E1_Mask* updates
            
            # if E1_Mask is starting this frame...
            if E1_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                E1_Mask.frameNStart = frameN  # exact frame index
                E1_Mask.tStart = t  # local t and not account for scr refresh
                E1_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(E1_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'E1_Mask.started')
                # update status
                E1_Mask.status = STARTED
                E1_Mask.setAutoDraw(True)
            
            # if E1_Mask is active this frame...
            if E1_Mask.status == STARTED:
                # update params
                pass
            
            # if E1_Mask is stopping this frame...
            if E1_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > E1_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    E1_Mask.tStop = t  # not accounting for scr refresh
                    E1_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'E1_Mask.stopped')
                    # update status
                    E1_Mask.status = FINISHED
                    E1_Mask.setAutoDraw(False)
            
            # *E2_Mask* updates
            
            # if E2_Mask is starting this frame...
            if E2_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                E2_Mask.frameNStart = frameN  # exact frame index
                E2_Mask.tStart = t  # local t and not account for scr refresh
                E2_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(E2_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'E2_Mask.started')
                # update status
                E2_Mask.status = STARTED
                E2_Mask.setAutoDraw(True)
            
            # if E2_Mask is active this frame...
            if E2_Mask.status == STARTED:
                # update params
                pass
            
            # if E2_Mask is stopping this frame...
            if E2_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > E2_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    E2_Mask.tStop = t  # not accounting for scr refresh
                    E2_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'E2_Mask.stopped')
                    # update status
                    E2_Mask.status = FINISHED
                    E2_Mask.setAutoDraw(False)
            
            # *E3_Mask* updates
            
            # if E3_Mask is starting this frame...
            if E3_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                E3_Mask.frameNStart = frameN  # exact frame index
                E3_Mask.tStart = t  # local t and not account for scr refresh
                E3_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(E3_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'E3_Mask.started')
                # update status
                E3_Mask.status = STARTED
                E3_Mask.setAutoDraw(True)
            
            # if E3_Mask is active this frame...
            if E3_Mask.status == STARTED:
                # update params
                pass
            
            # if E3_Mask is stopping this frame...
            if E3_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > E3_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    E3_Mask.tStop = t  # not accounting for scr refresh
                    E3_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'E3_Mask.stopped')
                    # update status
                    E3_Mask.status = FINISHED
                    E3_Mask.setAutoDraw(False)
            
            # *E4_Mask* updates
            
            # if E4_Mask is starting this frame...
            if E4_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                E4_Mask.frameNStart = frameN  # exact frame index
                E4_Mask.tStart = t  # local t and not account for scr refresh
                E4_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(E4_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'E4_Mask.started')
                # update status
                E4_Mask.status = STARTED
                E4_Mask.setAutoDraw(True)
            
            # if E4_Mask is active this frame...
            if E4_Mask.status == STARTED:
                # update params
                pass
            
            # if E4_Mask is stopping this frame...
            if E4_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > E4_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    E4_Mask.tStop = t  # not accounting for scr refresh
                    E4_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'E4_Mask.stopped')
                    # update status
                    E4_Mask.status = FINISHED
                    E4_Mask.setAutoDraw(False)
            
            # *E5_Mask* updates
            
            # if E5_Mask is starting this frame...
            if E5_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                E5_Mask.frameNStart = frameN  # exact frame index
                E5_Mask.tStart = t  # local t and not account for scr refresh
                E5_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(E5_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'E5_Mask.started')
                # update status
                E5_Mask.status = STARTED
                E5_Mask.setAutoDraw(True)
            
            # if E5_Mask is active this frame...
            if E5_Mask.status == STARTED:
                # update params
                pass
            
            # if E5_Mask is stopping this frame...
            if E5_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > E5_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    E5_Mask.tStop = t  # not accounting for scr refresh
                    E5_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'E5_Mask.stopped')
                    # update status
                    E5_Mask.status = FINISHED
                    E5_Mask.setAutoDraw(False)
            
            # *E6_Mask* updates
            
            # if E6_Mask is starting this frame...
            if E6_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                E6_Mask.frameNStart = frameN  # exact frame index
                E6_Mask.tStart = t  # local t and not account for scr refresh
                E6_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(E6_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'E6_Mask.started')
                # update status
                E6_Mask.status = STARTED
                E6_Mask.setAutoDraw(True)
            
            # if E6_Mask is active this frame...
            if E6_Mask.status == STARTED:
                # update params
                pass
            
            # if E6_Mask is stopping this frame...
            if E6_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > E6_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    E6_Mask.tStop = t  # not accounting for scr refresh
                    E6_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'E6_Mask.stopped')
                    # update status
                    E6_Mask.status = FINISHED
                    E6_Mask.setAutoDraw(False)
            
            # *E7_Mask* updates
            
            # if E7_Mask is starting this frame...
            if E7_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                E7_Mask.frameNStart = frameN  # exact frame index
                E7_Mask.tStart = t  # local t and not account for scr refresh
                E7_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(E7_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'E7_Mask.started')
                # update status
                E7_Mask.status = STARTED
                E7_Mask.setAutoDraw(True)
            
            # if E7_Mask is active this frame...
            if E7_Mask.status == STARTED:
                # update params
                pass
            
            # if E7_Mask is stopping this frame...
            if E7_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > E7_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    E7_Mask.tStop = t  # not accounting for scr refresh
                    E7_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'E7_Mask.stopped')
                    # update status
                    E7_Mask.status = FINISHED
                    E7_Mask.setAutoDraw(False)
            
            # *E8_Mask* updates
            
            # if E8_Mask is starting this frame...
            if E8_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                E8_Mask.frameNStart = frameN  # exact frame index
                E8_Mask.tStart = t  # local t and not account for scr refresh
                E8_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(E8_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'E8_Mask.started')
                # update status
                E8_Mask.status = STARTED
                E8_Mask.setAutoDraw(True)
            
            # if E8_Mask is active this frame...
            if E8_Mask.status == STARTED:
                # update params
                pass
            
            # if E8_Mask is stopping this frame...
            if E8_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > E8_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    E8_Mask.tStop = t  # not accounting for scr refresh
                    E8_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'E8_Mask.stopped')
                    # update status
                    E8_Mask.status = FINISHED
                    E8_Mask.setAutoDraw(False)
            
            # *F1_Mask* updates
            
            # if F1_Mask is starting this frame...
            if F1_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                F1_Mask.frameNStart = frameN  # exact frame index
                F1_Mask.tStart = t  # local t and not account for scr refresh
                F1_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(F1_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'F1_Mask.started')
                # update status
                F1_Mask.status = STARTED
                F1_Mask.setAutoDraw(True)
            
            # if F1_Mask is active this frame...
            if F1_Mask.status == STARTED:
                # update params
                pass
            
            # if F1_Mask is stopping this frame...
            if F1_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > F1_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    F1_Mask.tStop = t  # not accounting for scr refresh
                    F1_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'F1_Mask.stopped')
                    # update status
                    F1_Mask.status = FINISHED
                    F1_Mask.setAutoDraw(False)
            
            # *F2_Mask* updates
            
            # if F2_Mask is starting this frame...
            if F2_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                F2_Mask.frameNStart = frameN  # exact frame index
                F2_Mask.tStart = t  # local t and not account for scr refresh
                F2_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(F2_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'F2_Mask.started')
                # update status
                F2_Mask.status = STARTED
                F2_Mask.setAutoDraw(True)
            
            # if F2_Mask is active this frame...
            if F2_Mask.status == STARTED:
                # update params
                pass
            
            # if F2_Mask is stopping this frame...
            if F2_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > F2_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    F2_Mask.tStop = t  # not accounting for scr refresh
                    F2_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'F2_Mask.stopped')
                    # update status
                    F2_Mask.status = FINISHED
                    F2_Mask.setAutoDraw(False)
            
            # *F3_Mask* updates
            
            # if F3_Mask is starting this frame...
            if F3_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                F3_Mask.frameNStart = frameN  # exact frame index
                F3_Mask.tStart = t  # local t and not account for scr refresh
                F3_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(F3_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'F3_Mask.started')
                # update status
                F3_Mask.status = STARTED
                F3_Mask.setAutoDraw(True)
            
            # if F3_Mask is active this frame...
            if F3_Mask.status == STARTED:
                # update params
                pass
            
            # if F3_Mask is stopping this frame...
            if F3_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > F3_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    F3_Mask.tStop = t  # not accounting for scr refresh
                    F3_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'F3_Mask.stopped')
                    # update status
                    F3_Mask.status = FINISHED
                    F3_Mask.setAutoDraw(False)
            
            # *F4_Mask* updates
            
            # if F4_Mask is starting this frame...
            if F4_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                F4_Mask.frameNStart = frameN  # exact frame index
                F4_Mask.tStart = t  # local t and not account for scr refresh
                F4_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(F4_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'F4_Mask.started')
                # update status
                F4_Mask.status = STARTED
                F4_Mask.setAutoDraw(True)
            
            # if F4_Mask is active this frame...
            if F4_Mask.status == STARTED:
                # update params
                pass
            
            # if F4_Mask is stopping this frame...
            if F4_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > F4_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    F4_Mask.tStop = t  # not accounting for scr refresh
                    F4_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'F4_Mask.stopped')
                    # update status
                    F4_Mask.status = FINISHED
                    F4_Mask.setAutoDraw(False)
            
            # *F5_Mask* updates
            
            # if F5_Mask is starting this frame...
            if F5_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                F5_Mask.frameNStart = frameN  # exact frame index
                F5_Mask.tStart = t  # local t and not account for scr refresh
                F5_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(F5_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'F5_Mask.started')
                # update status
                F5_Mask.status = STARTED
                F5_Mask.setAutoDraw(True)
            
            # if F5_Mask is active this frame...
            if F5_Mask.status == STARTED:
                # update params
                pass
            
            # if F5_Mask is stopping this frame...
            if F5_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > F5_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    F5_Mask.tStop = t  # not accounting for scr refresh
                    F5_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'F5_Mask.stopped')
                    # update status
                    F5_Mask.status = FINISHED
                    F5_Mask.setAutoDraw(False)
            
            # *F6_Mask* updates
            
            # if F6_Mask is starting this frame...
            if F6_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                F6_Mask.frameNStart = frameN  # exact frame index
                F6_Mask.tStart = t  # local t and not account for scr refresh
                F6_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(F6_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'F6_Mask.started')
                # update status
                F6_Mask.status = STARTED
                F6_Mask.setAutoDraw(True)
            
            # if F6_Mask is active this frame...
            if F6_Mask.status == STARTED:
                # update params
                pass
            
            # if F6_Mask is stopping this frame...
            if F6_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > F6_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    F6_Mask.tStop = t  # not accounting for scr refresh
                    F6_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'F6_Mask.stopped')
                    # update status
                    F6_Mask.status = FINISHED
                    F6_Mask.setAutoDraw(False)
            
            # *F7_Mask* updates
            
            # if F7_Mask is starting this frame...
            if F7_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                F7_Mask.frameNStart = frameN  # exact frame index
                F7_Mask.tStart = t  # local t and not account for scr refresh
                F7_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(F7_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'F7_Mask.started')
                # update status
                F7_Mask.status = STARTED
                F7_Mask.setAutoDraw(True)
            
            # if F7_Mask is active this frame...
            if F7_Mask.status == STARTED:
                # update params
                pass
            
            # if F7_Mask is stopping this frame...
            if F7_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > F7_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    F7_Mask.tStop = t  # not accounting for scr refresh
                    F7_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'F7_Mask.stopped')
                    # update status
                    F7_Mask.status = FINISHED
                    F7_Mask.setAutoDraw(False)
            
            # *F8_Mask* updates
            
            # if F8_Mask is starting this frame...
            if F8_Mask.status == NOT_STARTED and tThisFlip >= 2.5-frameTolerance:
                # keep track of start time/frame for later
                F8_Mask.frameNStart = frameN  # exact frame index
                F8_Mask.tStart = t  # local t and not account for scr refresh
                F8_Mask.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(F8_Mask, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'F8_Mask.started')
                # update status
                F8_Mask.status = STARTED
                F8_Mask.setAutoDraw(True)
            
            # if F8_Mask is active this frame...
            if F8_Mask.status == STARTED:
                # update params
                pass
            
            # if F8_Mask is stopping this frame...
            if F8_Mask.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > F8_Mask.tStartRefresh + 0.15-frameTolerance:
                    # keep track of stop time/frame for later
                    F8_Mask.tStop = t  # not accounting for scr refresh
                    F8_Mask.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'F8_Mask.stopped')
                    # update status
                    F8_Mask.status = FINISHED
                    F8_Mask.setAutoDraw(False)
            if F8_Mask.status == FINISHED:
                win.mouseVisible = True
                
            # *grey_square* updates
            
            # if grey_square is starting this frame...
            if grey_square.status == NOT_STARTED and tThisFlip >= 4.65-frameTolerance:
                # keep track of start time/frame for later
                grey_square.frameNStart = frameN  # exact frame index
                grey_square.tStart = t  # local t and not account for scr refresh
                grey_square.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(grey_square, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'grey_square.started')
                # update status
                grey_square.status = STARTED
                grey_square.setAutoDraw(True)
            
            # if grey_square is active this frame...
            if grey_square.status == STARTED:
                # update params
                pass 
        
            # *A1_red* updates
            
            # if A1_red is active this frame...
            if A1_red.status == STARTED:
                # update params
                pass
            
            # *A2_red* updates
            
            # if A2_red is active this frame...
            if A2_red.status == STARTED:
                # update params
                pass
            
            # *A3_red* updates
            
            # if A3_red is active this frame...
            if A3_red.status == STARTED:
                # update params
                pass
            
            # *A4_red* updates
            
            # if A4_red is active this frame...
            if A4_red.status == STARTED:
                # update params
                pass
            
            # *A5_red* updates
            
            # if A5_red is active this frame...
            if A5_red.status == STARTED:
                # update params
                pass
            
            # *A6_red* updates
            
            # if A6_red is active this frame...
            if A6_red.status == STARTED:
                # update params
                pass
            
            # *A7_red* updates
            
            # if A7_red is active this frame...
            if A7_red.status == STARTED:
                # update params
                pass
            
            # *A8_red* updates
            
            # if A8_red is active this frame...
            if A8_red.status == STARTED:
                # update params
                pass
            
            # *B1_red* updates
            
            # if B1_red is active this frame...
            if B1_red.status == STARTED:
                # update params
                pass
            
            # *B2_red* updates
            
            # if B2_red is active this frame...
            if B2_red.status == STARTED:
                # update params
                pass
            
            # *B3_red* updates
            
            # if B3_red is active this frame...
            if B3_red.status == STARTED:
                # update params
                pass
            
            # *B4_red* updates
            
            # if B4_red is active this frame...
            if B4_red.status == STARTED:
                # update params
                pass
            
            # *B5_red* updates
            
            # if B5_red is active this frame...
            if B5_red.status == STARTED:
                # update params
                pass
            
            # *B6_red* updates
            
            # if B6_red is active this frame...
            if B6_red.status == STARTED:
                # update params
                pass
            
            # *B7_red* updates
            
            # if B7_red is active this frame...
            if B7_red.status == STARTED:
                # update params
                pass
            
            # *B8_red* updates
            
            # if B8_red is active this frame...
            if B8_red.status == STARTED:
                # update params
                pass
            
            # *C1_red* updates
            
            # if C1_red is active this frame...
            if C1_red.status == STARTED:
                # update params
                pass
            
            # *C2_red* updates
            
            # if C2_red is active this frame...
            if C2_red.status == STARTED:
                # update params
                pass
            
            # *C3_red* updates
            
            # if C3_red is active this frame...
            if C3_red.status == STARTED:
                # update params
                pass
            
            # *C4_red* updates
            
            # if C4_red is active this frame...
            if C4_red.status == STARTED:
                # update params
                pass
            
            # *C5_red* updates
            
            # if C5_red is active this frame...
            if C5_red.status == STARTED:
                # update params
                pass
            
            # *C6_red* updates
            
            # if C6_red is active this frame...
            if C6_red.status == STARTED:
                # update params
                pass
            
            # *C7_red* updates
            
            # if C7_red is active this frame...
            if C7_red.status == STARTED:
                # update params
                pass
            
            # *C8_red* updates
            
            # if C8_red is active this frame...
            if C8_red.status == STARTED:
                # update params
                pass
            
            # *D1_red* updates
            
            # if D1_red is active this frame...
            if D1_red.status == STARTED:
                # update params
                pass
            
            # *D2_red* updates
            
            # if D2_red is active this frame...
            if D2_red.status == STARTED:
                # update params
                pass
            
            # *D3_red* updates
            
            # if D3_red is active this frame...
            if D3_red.status == STARTED:
                # update params
                pass
            
            # *D4_red* updates
            
            # if D4_red is active this frame...
            if D4_red.status == STARTED:
                # update params
                pass
            
            # *D5_red* updates
            
            # if D5_red is active this frame...
            if D5_red.status == STARTED:
                # update params
                pass
            
            # *D6_red* updates
            
            # if D6_red is active this frame...
            if D6_red.status == STARTED:
                # update params
                pass
            
            # *D7_red* updates
            
            # if D7_red is active this frame...
            if D7_red.status == STARTED:
                # update params
                pass
            
            # *D8_red* updates
            
            # if D8_red is active this frame...
            if D8_red.status == STARTED:
                # update params
                pass
            
            # *E1_red* updates
            
            # if E1_red is active this frame...
            if E1_red.status == STARTED:
                # update params
                pass
            
            # *E2_red* updates
            
            # if E2_red is active this frame...
            if E2_red.status == STARTED:
                # update params
                pass
            
            # *E3_red* updates
            
            # if E3_red is active this frame...
            if E3_red.status == STARTED:
                # update params
                pass
            
            # *E4_red* updates
            
            # if E4_red is active this frame...
            if E4_red.status == STARTED:
                # update params
                pass
            
            # *E5_red* updates
            
            # if E5_red is active this frame...
            if E5_red.status == STARTED:
                # update params
                pass
            
            # *E6_red* updates
            
            # if E6_red is active this frame...
            if E6_red.status == STARTED:
                # update params
                pass
            
            # *E7_red* updates
            
            # if E7_red is active this frame...
            if E7_red.status == STARTED:
                # update params
                pass
            
            # *E8_red* updates
            
            # if E8_red is active this frame...
            if E8_red.status == STARTED:
                # update params
                pass
            
            # *F1_red* updates
            
            # if F1_red is active this frame...
            if F1_red.status == STARTED:
                # update params
                pass
            
            # *F2_red* updates
            
            # if F2_red is active this frame...
            if F2_red.status == STARTED:
                # update params
                pass
            
            # *F3_red* updates
            
            # if F3_red is active this frame...
            if F3_red.status == STARTED:
                # update params
                pass
            
            # *F4_red* updates
            
            # if F4_red is active this frame...
            if F4_red.status == STARTED:
                # update params
                pass
            
            # *F5_red* updates
            
            # if F5_red is active this frame...
            if F5_red.status == STARTED:
                # update params
                pass
            
            # *F6_red* updates
            
            # if F6_red is active this frame...
            if F6_red.status == STARTED:
                # update params
                pass
            
            # *F7_red* updates
            
            # if F7_red is active this frame...
            if F7_red.status == STARTED:
                # update params
                pass
            
            # *F8_red* updates
            
            # if F8_red is active this frame...
            if F8_red.status == STARTED:
                # update params
                pass
            # Run 'Each Frame' code from code_4
            # Each Frame tab
            if t >=4.65:
                for square_name in square_names:
                    red_square_name = square_name + "_red"
                    if mouse.isPressedIn(eval(square_name)) and square_name not in clicked_squares and num_clicked < 4:
                        eval(red_square_name).autoDraw = True
                        clicked_square_names.append(square_name)
                        clicked_squares = clicked_square_names.copy()
                        num_clicked += 1
            
                    #elif mouse.isPressedIn(eval(square_name)) and square_name in clicked_squares:
                        #eval(red_square_name).autoDraw = False
                        #clicked_square_names.remove(square_name)
                        #num_clicked -= 1
            
                #blocks.addData('clicked_square_names', clicked_square_names)
            
            
            # *SpacetoEnterAnswer* updates
            waitOnFlip = False
            
            # if SpacetoEnterAnswer is starting this frame...
            if SpacetoEnterAnswer.status == NOT_STARTED and tThisFlip >= 4.75-frameTolerance:
                # keep track of start time/frame for later
                SpacetoEnterAnswer.frameNStart = frameN  # exact frame index
                SpacetoEnterAnswer.tStart = t  # local t and not account for scr refresh
                SpacetoEnterAnswer.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(SpacetoEnterAnswer, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'SpacetoEnterAnswer.started')
                # update status
                SpacetoEnterAnswer.status = STARTED
                # keyboard checking is just starting
                waitOnFlip = True
                win.callOnFlip(SpacetoEnterAnswer.clock.reset)  # t=0 on next screen flip
                win.callOnFlip(SpacetoEnterAnswer.clearEvents, eventType='keyboard')  # clear events on next screen flip
            if SpacetoEnterAnswer.status == STARTED and not waitOnFlip:
                theseKeys = SpacetoEnterAnswer.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
                _SpacetoEnterAnswer_allKeys.extend(theseKeys)
                if len(_SpacetoEnterAnswer_allKeys):
                    SpacetoEnterAnswer.keys = _SpacetoEnterAnswer_allKeys[-1].name  # just the last key pressed
                    SpacetoEnterAnswer.rt = _SpacetoEnterAnswer_allKeys[-1].rt
                    SpacetoEnterAnswer.duration = _SpacetoEnterAnswer_allKeys[-1].duration
                    # a response ends the routine
                    continueRoutine = False
            
            # *EnterAnswer* updates
            
            # if EnterAnswer is starting this frame...
            if EnterAnswer.status == NOT_STARTED and tThisFlip >= 4.65-frameTolerance:
                # keep track of start time/frame for later
                EnterAnswer.frameNStart = frameN  # exact frame index
                EnterAnswer.tStart = t  # local t and not account for scr refresh
                EnterAnswer.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(EnterAnswer, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'EnterAnswer.started')
                # update status
                EnterAnswer.status = STARTED
                EnterAnswer.setAutoDraw(True)
            
            # if EnterAnswer is active this frame...
            if EnterAnswer.status == STARTED:
                # update params
                pass
            
            # *fixationCross1* updates
            
            # if fixationCross1 is starting this frame...
            if fixationCross1.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                fixationCross1.frameNStart = frameN  # exact frame index
                fixationCross1.tStart = t  # local t and not account for scr refresh
                fixationCross1.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(fixationCross1, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'fixationCross1.started')
                # update status
                fixationCross1.status = STARTED
                fixationCross1.setAutoDraw(True)
            
            # if fixationCross1 is active this frame...
            if fixationCross1.status == STARTED:
                # update params
                pass
            
            # if fixationCross1 is stopping this frame...
            if fixationCross1.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > fixationCross1.tStartRefresh + 1-frameTolerance:
                    # keep track of stop time/frame for later
                    fixationCross1.tStop = t  # not accounting for scr refresh
                    fixationCross1.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'fixationCross1.stopped')
                    # update status
                    fixationCross1.status = FINISHED
                    fixationCross1.setAutoDraw(False)
            
           
            
            # *hemisphereCue* updates
            
            # if hemisphereCue is starting this frame...
            if hemisphereCue.status == NOT_STARTED and tThisFlip >= 1-frameTolerance:
                # keep track of start time/frame for later
                hemisphereCue.frameNStart = frameN  # exact frame index
                hemisphereCue.tStart = t  # local t and not account for scr refresh
                hemisphereCue.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(hemisphereCue, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'hemisphereCue.started')
                # update status
                hemisphereCue.status = STARTED
                hemisphereCue.setAutoDraw(True)
            
            # if hemisphereCue is active this frame...
            if hemisphereCue.status == STARTED:
                # update params
                pass
            
            # if hemisphereCue is stopping this frame...
            if hemisphereCue.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > hemisphereCue.tStartRefresh + 1-frameTolerance:
                    # keep track of stop time/frame for later
                    hemisphereCue.tStop = t  # not accounting for scr refresh
                    hemisphereCue.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'hemisphereCue.stopped')
                    # update status
                    hemisphereCue.status = FINISHED
                    hemisphereCue.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, inputs=inputs, win=win)
                return
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in manipulationComponents:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "manipulation" ---
        for thisComponent in manipulationComponents:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        thisExp.addData('manipulation.stopped', globalClock.getTime())
        # store data for trials (TrialHandler)
        trials.addData('mouse.x', mouse.x)
        trials.addData('mouse.y', mouse.y)
        trials.addData('mouse.leftButton', mouse.leftButton)
        trials.addData('mouse.midButton', mouse.midButton)
        trials.addData('mouse.rightButton', mouse.rightButton)
        trials.addData('mouse.time', mouse.time)
        trials.addData('mouse.clicked_name', mouse.clicked_name)
        # Run 'End Routine' code from code_4
        trials.addData('clicked_square_names', clicked_square_names)
        
        # check responses
        if SpacetoEnterAnswer.keys in ['', [], None]:  # No response was made
            SpacetoEnterAnswer.keys = None
        trials.addData('SpacetoEnterAnswer.keys',SpacetoEnterAnswer.keys)
        if SpacetoEnterAnswer.keys != None:  # we had a response
            trials.addData('SpacetoEnterAnswer.rt', SpacetoEnterAnswer.rt)
            trials.addData('SpacetoEnterAnswer.duration', SpacetoEnterAnswer.duration)
        # Run 'End Routine' code from code_5
        # Update trial data when continuing
        if continue_experiment:
           trials.addData('clicked_square_names', clicked_square_names)
        
        # the Routine "manipulation" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        thisExp.nextEntry()
        
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
    # completed 1.0 repeats of 'trials'
    
    # Run 'End Experiment' code from code_4
    clicked_square_names  = []
    # Run 'End Experiment' code from code_5
    clicked_square_names = []
    
    # mark experiment as finished
    endExperiment(thisExp, win=win, inputs=inputs)


def saveData(thisExp):
    """
    Save data from this experiment
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    """
    filename = thisExp.dataFileName
    # these shouldn't be strictly necessary (should auto-save)
    thisExp.saveAsWideText(filename + '.csv', delim='auto')
    thisExp.saveAsPickle(filename)


def endExperiment(thisExp, inputs=None, win=None):
    """
    End this experiment, performing final shut down operations.
    
    This function does NOT close the window or end the Python process - use `quit` for this.
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    inputs : dict
        Dictionary of input devices by name.
    win : psychopy.visual.Window
        Window for this experiment.
    """
    if win is not None:
        # remove autodraw from all current components
        win.clearAutoDraw()
        # Flip one final time so any remaining win.callOnFlip() 
        # and win.timeOnFlip() tasks get executed
        win.flip()
    # mark experiment handler as finished
    thisExp.status = FINISHED
    # shut down eyetracker, if there is one
    if inputs is not None:
        if 'eyetracker' in inputs and inputs['eyetracker'] is not None:
            inputs['eyetracker'].setConnectionState(False)
    logging.flush()


def quit(thisExp, win=None, inputs=None, thisSession=None):
    """
    Fully quit, closing the window and ending the Python process.
    
    Parameters
    ==========
    win : psychopy.visual.Window
        Window to close.
    inputs : dict
        Dictionary of input devices by name.
    thisSession : psychopy.session.Session or None
        Handle of the Session object this experiment is being run from, if any.
    """
    thisExp.abort()  # or data files will save again on exit
    # make sure everything is closed down
    if win is not None:
        # Flip one final time so any remaining win.callOnFlip() 
        # and win.timeOnFlip() tasks get executed before quitting
        win.flip()
        win.close()
    if inputs is not None:
        if 'eyetracker' in inputs and inputs['eyetracker'] is not None:
            eyetracker.setConnectionState(False)
    logging.flush()
    if thisSession is not None:
        thisSession.stop()
    # terminate Python process
    core.quit()


# if running this experiment as a script...
if __name__ == '__main__':
    # call all functions in order
    expInfo = showExpInfoDlg(expInfo=expInfo)
    thisExp = setupData(expInfo=expInfo)
    logFile = setupLogging(filename=thisExp.dataFileName)
    win = setupWindow(expInfo=expInfo)
    inputs = setupInputs(expInfo=expInfo, thisExp=thisExp, win=win)
    run(
        expInfo=expInfo, 
        thisExp=thisExp, 
        win=win, 
        inputs=inputs
    )
    saveData(thisExp=thisExp)
    quit(thisExp=thisExp, win=win, inputs=inputs)
