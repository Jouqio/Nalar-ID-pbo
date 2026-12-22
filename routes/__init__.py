from . import admin, auth, kuis, kurikulum, leaderboard, siswa

BLUEPRINTS = [auth.bp, siswa.bp, kurikulum.bp, kuis.bp, leaderboard.bp, admin.bp]

__all__ = ["BLUEPRINTS"]
