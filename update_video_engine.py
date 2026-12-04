
import json
import os
import shutil
import subprocess
from pathlib import Path


class VideoStudioTools:
    """Lightweight FFmpeg tools for STONIC AI Video Studio."""

    def __init__(self):
        self.ffmpeg = shutil.which("ffmpeg")
        self.ffprobe = shutil.which("ffprobe")
        self.project_dir = Path("projects") / "video_studio"
        self.project_dir.mkdir(parents=True, exist_ok=True)

    def _check_ffmpeg(self):
        if not self.ffmpeg:
            raise RuntimeError("FFmpeg is not available in PATH.")

    def save_project(self, project, filename="stonic_project.json"):
        self.project_dir.mkdir(parents=True, exist_ok=True)
        path = self.project_dir / Path(filename).name
        temporary = path.with_suffix(".tmp")

        with temporary.open("w", encoding="utf-8") as file:
            json.dump(project, file, ensure_ascii=False, indent=2)

        temporary.replace(path)
        return {
            "success": True,
            "message": "Project saved.",
            "path": str(path)
        }

    def load_project(self, filename="stonic_project.json"):
        path = self.project_dir / Path(filename).name

        if not path.exists():
            return {
                "success": False,
                "message": "Project file not found."
            }

        with path.open("r", encoding="utf-8") as file:
            project = json.load(file)

        return {
            "success": True,
            "project": project,
            "path": str(path)
        }

    def _srt_time(self, seconds):
        milliseconds = int(max(0, seconds) * 1000)
        hours, remainder = divmod(milliseconds, 3600000)
        minutes, remainder = divmod(remainder, 60000)
        secs, millis = divmod(remainder, 1000)
        return f"{hours:02}:{minutes:02}:{secs:02},{millis:03}"

    def generate_subtitles(self, scenes, output_path):
        if not isinstance(scenes, list) or not scenes:
            return {
                "success": False,
                "message": "A non-empty scenes list is required."
            }

        output = Path(output_path)
        output.parent.mkdir(parents=True, exist_ok=True)

        current_time = 0.0
        subtitle_number = 1
        entries = []

        for scene in scenes:
            if not isinstance(scene, dict):
                continue

            try:
                duration = max(
                    1.0,
                    float(scene.get("duration_seconds", 5))
                )
            except (TypeError, ValueError):
                duration = 5.0

            caption = (
                scene.get("subtitle")
                or scene.get("dialogue")
                or scene.get("narration")
                or ""
            )
            caption = str(caption).strip()

            if caption:
                start = self._srt_time(current_time)
                end = self._srt_time(current_time + duration)
                entries.append(
                    f"{subtitle_number}\n{start} --> {end}\n{caption}\n"
                )
                subtitle_number += 1

            current_time += duration

        output.write_text(
            "\n".join(entries),
            encoding="utf-8-sig"
        )

        return {
            "success": True,
            "message": "Subtitle file created.",
            "subtitle_path": str(output),
            "subtitle_count": len(entries),
            "timing_status": "Estimated from scene durations"
        }

    def _has_audio(self, video_path):
        if not self.ffprobe:
            return False

        result = subprocess.run(
            [
                self.ffprobe, "-v", "error",
                "-select_streams", "a:0",
                "-show_entries", "stream=index",
                "-of", "csv=p=0",
                str(video_path)
            ],
            capture_output=True,
            text=True,
            check=False
        )
        return bool(result.stdout.strip())

    def export_mp4(
        self,
        video_path,
        output_path,
        quality="720p",
        music_path=None,
        subtitle_path=None
    ):
        self._check_ffmpeg()

        source = Path(video_path)
        output = Path(output_path)

        if not source.is_file():
            return {
                "success": False,
                "message": "Input video file not found."
            }

        output.parent.mkdir(parents=True, exist_ok=True)

        sizes = {
            "720p": "1280:720",
            "1080p": "1920:1080"
        }
        size = sizes.get(str(quality).lower(), sizes["720p"])

        command = [
            self.ffmpeg, "-y",
            "-i", str(source)
        ]

        valid_music = music_path and Path(music_path).is_file()
        valid_subtitles = (
            subtitle_path and Path(subtitle_path).is_file()
        )

        if valid_music:
            command.extend(["-i", str(music_path)])

        if valid_subtitles:
            command.extend(["-i", str(subtitle_path)])

        command.extend([
            "-map", "0:v:0",
            "-vf", f"scale={size}:force_original_aspect_ratio=decrease,"
                   f"pad={size}:(ow-iw)/2:(oh-ih)/2",
            "-c:v", "libx264",
            "-preset", "veryfast",
            "-crf", "23",
            "-pix_fmt", "yuv420p"
        ])

        if valid_music:
            if self._has_audio(source):
                command.extend([
                    "-filter_complex",
                    "[0:a:0]volume=1[a0];"
                    "[1:a:0]volume=0.20[a1];"
                    "[a0][a1]amix=inputs=2:duration=first:"
                    "dropout_transition=2[aout]",
                    "-map", "[aout]"
                ])
            else:
                command.extend([
                    "-map", "1:a:0",
                    "-af", "volume=0.20"
                ])
            command.extend(["-c:a", "aac"])
        else:
            command.extend(["-map", "0:a?", "-c:a", "aac"])

        if valid_subtitles:
            subtitle_input_index = 2 if valid_music else 1
            command.extend([
                "-map", f"{subtitle_input_index}:s:0",
                "-c:s", "mov_text"
            ])

        command.extend(["-shortest", str(output)])

        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            check=False
        )

        if result.returncode != 0:
            return {
                "success": False,
                "message": "MP4 export failed.",
                "error": result.stderr[-1500:]
            }

        return {
            "success": True,
            "message": "MP4 exported successfully.",
            "output_path": str(output),
            "quality": quality
        }

    def create_thumbnail(self, video_path, output_path, second=1):
        self._check_ffmpeg()

        source = Path(video_path)
        output = Path(output_path)

        if not source.is_file():
            return {
                "success": False,
                "message": "Input video file not found."
            }

        output.parent.mkdir(parents=True, exist_ok=True)

        result = subprocess.run(
            [
                self.ffmpeg, "-y",
                "-ss", str(max(0, float(second))),
                "-i", str(source),
                "-frames:v", "1",
                "-vf", "scale=1280:-2",
                str(output)
            ],
            capture_output=True,
            text=True,
            check=False
        )

        if result.returncode != 0:
            return {
                "success": False,
                "message": "Thumbnail creation failed.",
                "error": result.stderr[-1000:]
            }

        return {
            "success": True,
            "message": "Thumbnail created.",
            "thumbnail_path": str(output)
        }


video_tools = VideoStudioTools()
